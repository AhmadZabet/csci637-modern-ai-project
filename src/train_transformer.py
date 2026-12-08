"""Check or fine-tune pinned BERT-Mini using only frozen train/validation inputs."""
import argparse
import hashlib
import json
import os
import random
from importlib.metadata import version

from common import ROOT, read, save

os.environ['HF_HOME'] = str(ROOT / 'data/.hf_cache')
os.environ['HF_HUB_DISABLE_TELEMETRY'] = '1'
import numpy as np
import torch
from torch.nn import functional as F
from torch.utils.data import DataLoader
from transformers import BertConfig, BertForSequenceClassification, BertTokenizer, get_linear_schedule_with_warmup
from huggingface_hub import hf_hub_download
from train_classical import metrics

EXPERIMENT = ROOT / 'data/annotations/phase3_experiment.json'
MODEL_DIR = ROOT / 'models/phase3_transformer'


def data_and_config():
    """Verify the exact revised Phase 2 data before using it in Phase 3."""
    config = read(EXPERIMENT)
    data = read(ROOT / config['data']['frozen_train_validation'])
    digest = hashlib.sha256(json.dumps(data,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
    baseline = read(ROOT / 'reports/phase2_revision_validation.json')
    if digest != config['data']['sha256'] or digest != baseline['data_fingerprint']:
        raise ValueError('Phase 3 inputs differ from the frozen revised Phase 2 inputs')
    for split,rows in data.items():
        if split not in ['train','validation'] or len(rows) != config['data']['sizes'][split]:
            raise ValueError('Unexpected training/validation split')
        if any(r['subject'] not in config['classes'] for r in rows):
            raise ValueError('Invalid class label')
    return config,data


def seed_run(config):
    """Initialize the same model-head seed for each declared learning rate."""
    seed = config['training']['random_seed']
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.set_num_threads(config['training']['cpu_threads'])
    torch.use_deterministic_algorithms(True)


def load_pretrained(config):
    """Load a fixed public checkpoint with a newly initialized four-class head."""
    base = config['base_model']
    # This legacy checkpoint supplies vocab.txt, not a serialized tokenizer.
    vocab_path = hf_hub_download(base['name'],'vocab.txt',revision=base['revision'])
    with open(vocab_path,encoding='utf-8') as stream:
        vocabulary = {token.rstrip('\n'):i for i,token in enumerate(stream)}
    if len(vocabulary) != 30522 or vocabulary.get('[CLS]') != 101 or vocabulary.get('[SEP]') != 102:
        raise ValueError('Unexpected pinned BERT vocabulary')
    tokenizer = BertTokenizer(vocab=vocabulary,do_lower_case=True,model_max_length=512)
    # The legacy config omits model_type; select its documented BERT class explicitly.
    config_path = hf_hub_download(base['name'],'config.json',revision=base['revision'])
    with open(config_path,encoding='utf-8') as stream:
        settings = json.load(stream)
    settings.update(num_labels=len(config['classes']),id2label=dict(enumerate(config['classes'])),
                    label2id={label:i for i,label in enumerate(config['classes'])})
    model = BertForSequenceClassification.from_pretrained(
        base['name'],revision=base['revision'],config=BertConfig(**settings),use_safetensors=False)
    return tokenizer,model


def tensor_data(tokenizer,rows,config):
    """Tokenize question text only; answers/passages/IDs are not features."""
    encoded = tokenizer([r['question'] for r in rows],padding=True,truncation=True,
                        max_length=config['training']['max_length'],return_tensors='pt')
    labels = torch.tensor([config['classes'].index(r['subject']) for r in rows],dtype=torch.long)
    return [{**{k:v[i] for k,v in encoded.items()},'labels':labels[i]} for i in range(len(rows))]


def predict(model,loader):
    """Get validation predictions without gradients or parameter updates."""
    model.eval()
    predictions = []
    with torch.no_grad():
        for batch in loader:
            inputs = {k:v for k,v in batch.items() if k != 'labels'}
            predictions.extend(model(**inputs).logits.argmax(dim=-1).tolist())
    return predictions


def check():
    """Exercise encoder gradients on two training questions, without an update."""
    config,data = data_and_config()
    seed_run(config)
    tokenizer,model = load_pretrained(config)
    probe = model.bert.encoder.layer[0].attention.self.query.weight
    before = probe.detach().clone()
    batch = next(iter(DataLoader(tensor_data(tokenizer,data['train'][:2],config),batch_size=2)))
    labels = batch.pop('labels')
    loss = F.cross_entropy(model(**batch).logits,labels)
    loss.backward()
    encoder_gradient = model.bert.encoder.layer[0].attention.self.query.weight.grad
    if encoder_gradient is None or not torch.isfinite(encoder_gradient).all() or not encoder_gradient.abs().sum() > 0:
        raise RuntimeError('Encoder gradient check failed')
    if not torch.equal(before,probe.detach()):
        raise RuntimeError('Setup check unexpectedly changed encoder parameters')
    parameter_count = sum(p.numel() for p in model.parameters())
    result = {'stage':'setup_check_only_no_optimizer_update','base_model':config['base_model'],
              'sizes':{s:len(rows) for s,rows in data.items()},
              'parameters':parameter_count,'trainable_parameters':sum(p.numel() for p in model.parameters() if p.requires_grad),
              'encoder_gradient_check':True,'optimizer_update':False,'test_loaded':False,'device':'cpu',
              'versions':{p:version(p) for p in ['torch','transformers','tokenizers','safetensors','scikit-learn']}}
    base = config['base_model']
    result['base_file_sha256'] = {}
    for name in ['config.json','vocab.txt','pytorch_model.bin']:
        path = hf_hub_download(base['name'],name,revision=base['revision'],local_files_only=True)
        with open(path,'rb') as stream:
            result['base_file_sha256'][name] = hashlib.file_digest(stream,'sha256').hexdigest()
    save(ROOT/'reports/phase3_setup_check.json',result)
    print(json.dumps(result,indent=2))


def train():
    """Fine-tune all encoder weights and select checkpoints on validation only."""
    config,data = data_and_config()
    report_path = ROOT/'reports/phase3_validation.json'
    if report_path.exists() or (MODEL_DIR/'best').exists():
        raise ValueError('Preserve an existing Phase 3 run; do not silently overwrite')
    classes = config['classes']
    settings = config['training']
    counts = {label:sum(r['subject']==label for r in data['train']) for label in classes}
    weights = torch.tensor([len(data['train'])/(len(classes)*counts[c]) for c in classes],dtype=torch.float32)
    best_score,best,history = None,None,[]
    for lr in settings['learning_rates']:
        seed_run(config)
        tokenizer,model = load_pretrained(config)
        training = tensor_data(tokenizer,data['train'],config)
        validation = tensor_data(tokenizer,data['validation'],config)
        generator = torch.Generator().manual_seed(settings['random_seed'])
        train_loader = DataLoader(training,batch_size=settings['batch_size'],shuffle=True,generator=generator,num_workers=0)
        val_loader = DataLoader(validation,batch_size=settings['batch_size'],shuffle=False,num_workers=0)
        optimizer = torch.optim.AdamW(model.parameters(),lr=lr,weight_decay=settings['weight_decay'])
        total_steps = len(train_loader)*settings['epochs_per_learning_rate']
        scheduler = get_linear_schedule_with_warmup(optimizer,int(total_steps*settings['warmup_ratio']),total_steps)
        for epoch in range(1,settings['epochs_per_learning_rate']+1):
            model.train()
            loss_sum,seen = 0.0,0
            for batch in train_loader:
                labels = batch.pop('labels')
                optimizer.zero_grad(set_to_none=True)
                per_item = F.cross_entropy(model(**batch).logits,labels,reduction='none')
                loss = (per_item*weights[labels]).mean()
                if not torch.isfinite(loss):
                    raise RuntimeError('Nonfinite loss')
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(),settings['gradient_clip_norm'])
                optimizer.step()
                scheduler.step()
                loss_sum += float(loss.detach())*len(labels)
                seen += len(labels)
            predicted = predict(model,val_loader)
            scores = metrics([r['subject'] for r in data['validation']],[classes[i] for i in predicted],classes)
            history.append({'learning_rate':lr,'epoch':epoch,'weighted_training_loss':loss_sum/seen,
                            'validation_accuracy':scores['accuracy'],'validation_macro_f1':scores['macro_f1']})
            rank = scores['macro_f1'],scores['accuracy']
            print(f'lr={lr}, epoch={epoch}: validation accuracy={scores["accuracy"]:.4f}, macro-F1={scores["macro_f1"]:.4f}',flush=True)
            if best_score is None or rank > best_score:
                best_score = rank
                best = {'learning_rate':lr,'epoch':epoch,'validation':scores,
                        'predictions':[{'id':r['id'],'true_subject':r['subject'],'predicted_subject':classes[i]}
                                       for r,i in zip(data['validation'],predicted)]}
                model.save_pretrained(MODEL_DIR/'best',safe_serialization=True)
                tokenizer.save_pretrained(MODEL_DIR/'best')
    report={'stage':'validation_selected_test_not_loaded','base_model':config['base_model'],
            'data_sha256':config['data']['sha256'],'settings':settings,'candidate_history':history,'selected':best,
            'class_weights':dict(zip(classes,weights.tolist())),
            'versions':{p:version(p) for p in ['torch','transformers','tokenizers','safetensors','scikit-learn']}}
    save(report_path,report)
    save(MODEL_DIR/'best/training_manifest.json',report)
    print('Saved validation-selected model. Test questions were not loaded.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--train',action='store_true',help='Fine-tune; without this flag, run setup checks only')
    args = parser.parse_args()
    train() if args.train else check()
