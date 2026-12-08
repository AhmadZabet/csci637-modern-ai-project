"""Score the two validation-selected baselines without fitting or tuning."""
import hashlib
import argparse
import json
from pathlib import Path
from collections import Counter

import joblib
import numpy as np

from common import ROOT, key, read, save
from train_classical import load_split, metrics

OUTPUT = ROOT / "reports/phase2_test_comparison.json"


def evaluate():
    """Verify frozen models and data, then score the reserved classification test."""
    config = read(ROOT / "data/annotations/phase2_experiment.json")
    training = load_split(config, "train")
    validation = load_split(config, "validation")
    models, provenance = {}, {}
    for name in ["classical", "neural"]:
        model_path = ROOT / f"models/{name}.joblib"
        report_path = ROOT / f"reports/phase2_{name}_validation.json"
        report = read(report_path)
        if report["selected_parameters"] != config["selected_parameters"][name]:
            raise ValueError(f"{name} selection differs from the recorded setup")
        if report["tfidf"] != config["tfidf"]:
            raise ValueError(f"{name} TF-IDF configuration changed")
        for split in ["train", "validation"]:
            if report["data_fingerprints"][split] != config["splits"][split]["model_fields_sha256"]:
                raise ValueError(f"{name} used different {split} data")
        model = joblib.load(model_path)
        params = model.named_steps["classifier"].get_params()
        expected = config["selected_parameters"][name]
        actual = ({"C": params["C"], "class_weight": params["class_weight"]} if name == "classical"
                  else {"hidden_units": params["hidden_layer_sizes"][0], "alpha": params["alpha"]})
        if actual != expected or params["random_state"] != config["random_seed"]:
            raise ValueError(f"{name} saved model settings changed")
        vectorizer = model.named_steps["tfidf"]
        for setting, value in config["tfidf"].items():
            if vectorizer.get_params()[setting] != (tuple(value) if setting == "ngram_range" else value):
                raise ValueError(f"{name} saved vectorizer settings changed")
        predicted = model.predict([r["question"] for r in validation]).tolist()
        if predicted != [r["predicted_subject"] for r in report["predictions"]]:
            raise ValueError(f"{name} no longer reproduces validation predictions")
        models[name] = model
        provenance[name] = {
            "model_sha256": hashlib.sha256(model_path.read_bytes()).hexdigest(),
            "validation_report_sha256": hashlib.sha256(report_path.read_bytes()).hexdigest(),
            "selected_parameters": expected,
        }
    first, second = [models[name].named_steps["tfidf"] for name in ["classical", "neural"]]
    if first.vocabulary_ != second.vocabulary_ or not np.array_equal(first.idf_, second.idf_):
        raise ValueError("Baselines have different fitted text representations")
    fingerprints = {s: config["splits"][s]["model_fields_sha256"] for s in ["train", "validation", "test"]}
    if OUTPUT.exists():
        previous = read(OUTPUT)
        if previous["data_fingerprints"] != fingerprints or any(
            previous["provenance"][name]["selected_parameters"] != provenance[name]["selected_parameters"]
            for name in models
        ):
            raise ValueError("A final comparison already exists for different data or selected settings")
    # Load held-out records only after checking the selected models.
    test = load_split(config, "test")
    question_sets = [{key(r["question"]) for r in rows} for rows in [training, validation, test]]
    if any(question_sets[i] & question_sets[j] for i,j in [(0,1),(0,2),(1,2)]):
        raise ValueError("Normalized question overlap between splits")
    x_test = [r["question"] for r in test]
    y_test = [r["subject"] for r in test]
    results = {}
    predictions = {}
    for name, model in models.items():
        predicted = model.predict(x_test)
        predictions[name] = predicted.tolist()
        results[name] = metrics(y_test, predicted, config["classes"])
    majority = Counter(r["subject"] for r in training).most_common(1)[0][0]
    results["majority_reference"] = metrics(y_test, [majority]*len(test), config["classes"])
    rows = [{"id": row["id"], "true_subject": row["subject"],
             **{name: predictions[name][i] for name in models}} for i,row in enumerate(test)]
    report = {
        "stage": "fixed_test_evaluated_no_further_tuning", "evaluation_date": "2026-11-24",
        "task": "Four-class question subject classification only",
        "sizes": {"train": len(training), "validation": len(validation), "test": len(test)},
        "random_seed": config["random_seed"], "data_fingerprints": fingerprints,
        "provenance": provenance, "results": results, "predictions": rows,
        "error_ids": {name: [r["id"] for r in rows if r[name] != r["true_subject"]] for name in models},
        "acceptance_targets": {name: {"accuracy_at_least_0.85": r["accuracy"] >= .85,
            "macro_f1_at_least_0.80": r["macro_f1"] >= .80} for name,r in results.items() if name in models},
        "limitations": ["Small imbalanced training and validation subsets; one seed.",
            "Curated, previously reviewed test questions are not a random unseen-content benchmark.",
            "Classical search includes class weighting; neural search does not. This compares complete pipelines.",
            "No answer-generation, learning-outcome, retrieval or challenge-behavior performance measured.",
            "Do not use these test scores to tune these baselines; preserve this test set for Phase 3."],
    }
    if OUTPUT.exists():
        # Retraining may serialize different bytes despite identical predictions.
        # Verify the results while retaining the original scoring provenance.
        previous = read(OUTPUT)
        if {k: v for k, v in previous.items() if k != "provenance"} != {
            k: v for k, v in report.items() if k != "provenance"
        }:
            raise ValueError("Repeated evaluation differs from the saved final comparison")
        print("Reproduced the recorded results; preserved original report and artifact hashes.")
    else:
        save(OUTPUT, report)
    for name, result in results.items():
        print(f"{name}: test accuracy={result['accuracy']:.4f}; macro-F1={result['macro_f1']:.4f}")
    print("No models were fitted or tuned. Saved", OUTPUT)


def evaluate_revision(artifact_root=None):
    """Score the frozen post-feedback models on the original 100 test questions."""
    artifact_root = ROOT if artifact_root is None else artifact_root
    config = read(ROOT / 'data/annotations/phase2_revision.json')
    original = read(ROOT / 'data/annotations/phase2_experiment.json')
    validation = read(artifact_root / 'reports/phase2_revision_validation.json')
    frozen = read(artifact_root / 'data/annotations/phase2_revision_frozen_data.json')
    digest = hashlib.sha256(json.dumps(frozen,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
    if digest != validation['data_fingerprint']:
        raise ValueError('Frozen revised data changed')
    models = {}
    provenance = {}
    for name in ['classical','neural']:
        report = validation['results'][name]
        if report['selected_parameters'] != config['selected_parameters'][name]:
            raise ValueError('Revised selection changed')
        path = artifact_root / f'models/phase2_revision/{name}.joblib'
        artifact_hash = hashlib.sha256(path.read_bytes()).hexdigest()
        if artifact_hash != report['model_sha256']:
            raise ValueError('Revised model changed since selection')
        model = joblib.load(path)
        vectorizer = model.named_steps['tfidf']
        for setting,value in config['tfidf'].items():
            if vectorizer.get_params()[setting] != (tuple(value) if setting=='ngram_range' else value):
                raise ValueError('Revised TF-IDF settings changed')
        actual = model.named_steps['classifier'].get_params()
        expected = report['selected_parameters']
        if name == 'classical':
            if actual['C'] != expected['C'] or actual['class_weight'] is not None:
                raise ValueError('Revised classical model configuration changed')
        elif actual['hidden_layer_sizes'] != (expected['hidden_units'],) or actual['alpha'] != expected['alpha']:
            raise ValueError('Revised neural model configuration changed')
        predicted = model.predict([r['question'] for r in frozen['validation']])
        if predicted.tolist() != [r['predicted_subject'] for r in report['predictions']]:
            raise ValueError('Revised model does not reproduce validation predictions')
        if metrics([r['subject'] for r in frozen['validation']],predicted,original['classes']) != report['validation']:
            raise ValueError('Revised validation metrics differ')
        models[name] = model
        provenance[name] = artifact_hash
    first,second = [models[n].named_steps['tfidf'] for n in ['classical','neural']]
    if first.vocabulary_ != second.vocabulary_ or not np.array_equal(first.idf_,second.idf_):
        raise ValueError('Revised representations differ')
    # The original loader checks the exact test question/label IDs and fingerprint.
    test = load_split(original,'test')
    sets = [{key(r['question']) for r in rows} for rows in [frozen['train'],frozen['validation'],test]]
    if any(sets[i]&sets[j] for i,j in [(0,1),(0,2),(1,2)]):
        raise ValueError('Question overlap with revised split or original test')
    truth = [r['subject'] for r in test]
    predictions = {name:model.predict([r['question'] for r in test]).tolist() for name,model in models.items()}
    majority = Counter(r['subject'] for r in frozen['train']).most_common(1)[0][0]
    results = {name:metrics(truth,predicted,original['classes']) for name,predicted in predictions.items()}
    results['majority_reference'] = metrics(truth,[majority]*len(test),original['classes'])
    output = {'stage':'post_feedback_test_comparison_previously_observed_test',
        'evaluation_date':'2026-12-08','data_fingerprint':digest,
        'test_model_fields_sha256':original['splits']['test']['model_fields_sha256'],
        'model_sha256':provenance,'selected_parameters':config['selected_parameters'],
        'sizes':{s:len(rows) for s,rows in frozen.items()},'test_size':len(test),
        'label_provenance':validation['label_provenance'],'results':results,
        'predictions':[{'id':r['id'],'true_subject':r['subject'],**{n:p[i] for n,p in predictions.items()}} for i,r in enumerate(test)],
        'original_test_results':read(ROOT/'reports/phase2_test_comparison.json')['results'],
        'limitations':['Test scores were observed before this feedback-driven revision; this is not a pristine first test.',
            'Same-model AI self-review is not independent label validation. AI labeling errors can affect both training and validation.',
            'Data expansion and weighting both changed; improvements cannot be causally attributed to either alone.',
            'No test-driven retuning, no answer-generation or retrieval evaluation.'],
        'acceptance_targets':{name:{'accuracy_at_least_0.85':r['accuracy']>=.85,'macro_f1_at_least_0.80':r['macro_f1']>=.80}
                              for name,r in results.items() if name in models}}
    destination = artifact_root/'reports/phase2_revision_test.json'
    if destination.exists() and read(destination) != output:
        raise ValueError('Preserve the existing revised test comparison; do not overwrite different results')
    save(destination,output)
    for name,r in results.items():
        print(f'{name}: revised test accuracy={r["accuracy"]:.4f}; macro-F1={r["macro_f1"]:.4f}')
    print('No fitting or tuning occurred. Original test results/models preserved.')


def evaluate_transformer():
    """Compare the frozen transformer and archived revised baseline predictions."""
    from transformers import BertForSequenceClassification, BertTokenizer
    from torch.utils.data import DataLoader
    from train_transformer import data_and_config, seed_run, tensor_data, predict

    config,frozen = data_and_config()
    selection = read(ROOT/'reports/phase3_validation.json')
    verification = read(ROOT/'reports/phase3_training_verification.json')
    original = read(ROOT/'data/annotations/phase2_experiment.json')
    baseline = read(ROOT/'reports/phase2_revision_test.json')
    chosen = config['selected_checkpoint']
    if selection['data_sha256'] != config['data']['sha256'] or baseline['data_fingerprint'] != selection['data_sha256']:
        raise ValueError('Transformer and baselines used different frozen inputs')
    if (chosen['learning_rate'],chosen['epoch']) != (selection['selected']['learning_rate'],selection['selected']['epoch']):
        raise ValueError('Transformer selection changed')
    checkpoint = ROOT/chosen['path']
    for filename,expected_hash in verification['checkpoint_file_sha256'].items():
        if hashlib.sha256((checkpoint/filename).read_bytes()).hexdigest() != expected_hash:
            raise ValueError(f'Frozen transformer artifact changed: {filename}')
    if chosen['model_sha256'] != verification['checkpoint_file_sha256']['model.safetensors']:
        raise ValueError('Transformer model hash differs from frozen selection')
    seed_run(config)
    model = BertForSequenceClassification.from_pretrained(checkpoint,local_files_only=True)
    tokenizer = BertTokenizer.from_pretrained(checkpoint,local_files_only=True)
    if model.config.id2label != dict(enumerate(config['classes'])):
        raise ValueError('Transformer class mapping changed')
    val_loader = DataLoader(tensor_data(tokenizer,frozen['validation'],config),batch_size=16,shuffle=False)
    val_pred = [config['classes'][i] for i in predict(model,val_loader)]
    if val_pred != [r['predicted_subject'] for r in selection['selected']['predictions']]:
        raise ValueError('Saved transformer no longer reproduces validation predictions')
    if metrics([r['subject'] for r in frozen['validation']],val_pred,config['classes']) != selection['selected']['validation']:
        raise ValueError('Transformer validation metrics changed')
    test_fingerprint = config['data']['test_model_fields_sha256']
    if baseline['test_model_fields_sha256'] != test_fingerprint or original['splits']['test']['model_fields_sha256'] != test_fingerprint:
        raise ValueError('Different test inputs in model comparison')
    # No test questions are loaded until the checkpoint/selection checks pass.
    test = load_split(original,'test')
    if [r['id'] for r in baseline['predictions']] != [r['id'] for r in test]:
        raise ValueError('Baseline and transformer test IDs/order differ')
    truth = [r['subject'] for r in test]
    if [r['true_subject'] for r in baseline['predictions']] != truth:
        raise ValueError('Baseline and transformer test labels differ')
    sets = [{key(r['question']) for r in rows} for rows in [frozen['train'],frozen['validation'],test]]
    if any(sets[i]&sets[j] for i,j in [(0,1),(0,2),(1,2)]):
        raise ValueError('Question overlap among frozen splits')
    for name in ['classical','neural']:
        recomputed = metrics(truth,[r[name] for r in baseline['predictions']],config['classes'])
        if recomputed != baseline['results'][name]:
            raise ValueError('Archived baseline metrics/predictions are inconsistent')
    test_loader = DataLoader(tensor_data(tokenizer,test,config),batch_size=16,shuffle=False)
    predictions = [config['classes'][i] for i in predict(model,test_loader)]
    lengths = [len(tokenizer.encode(r['question'],add_special_tokens=True,truncation=False)) for r in test]
    results = {name:baseline['results'][name] for name in ['classical','neural','majority_reference']}
    results['transformer'] = metrics(truth,predictions,config['classes'])
    records = [{'id':r['id'],'question':r['question'],'true_subject':r['subject'],
                'classical':baseline['predictions'][i]['classical'],'neural':baseline['predictions'][i]['neural'],
                'transformer':predictions[i],'token_count_before_truncation':lengths[i],
                'truncated':lengths[i]>config['training']['max_length']} for i,r in enumerate(test)]
    report = {'stage':'fixed_test_comparison_no_further_tuning','evaluation_date':'2026-12-09',
        'task':config['task'],'sizes':config['data']['sizes'],'data_sha256':selection['data_sha256'],
        'test_model_fields_sha256':test_fingerprint,'base_model':config['base_model'],
        'selected_transformer':{'learning_rate':chosen['learning_rate'],'epoch':chosen['epoch'],'model_sha256':chosen['model_sha256']},
        'checkpoint_file_sha256':verification['checkpoint_file_sha256'],
        'baseline_report_sha256':hashlib.sha256((ROOT/'reports/phase2_revision_test.json').read_bytes()).hexdigest(),
        'baseline_source':'Archived revised-baseline predictions, verified against identical test IDs/labels and recomputed metrics.',
        'results':results,'predictions':records,
        'error_ids':{name:[r['id'] for r in records if r[name]!=r['true_subject']] for name in ['classical','neural','transformer']},
        'truncation':{'max_tokens':config['training']['max_length'],'test_questions_truncated':sum(r['truncated'] for r in records)},
        'acceptance_targets':{name:{'accuracy_at_least_0.85':scores['accuracy']>=.85,'macro_f1_at_least_0.80':scores['macro_f1']>=.80}
                              for name,scores in results.items() if name!='majority_reference'},
        'limitations':['The original curated test set had already been observed in Phase 2; this is a fixed-set follow-up comparison.',
            'One seed and only 100 test questions do not establish robust statistical superiority.',
            'Frozen training/validation labels include same-model AI self-review and recorded human confirmations.',
            'All classifiers use question text only, but TF-IDF and pretrained BERT representations differ; BERT truncates at 128 tokens.',
            'No answer-generation, retrieval, learning-outcome evaluation or further test-guided tuning.']}
    for filename,expected_hash in verification['checkpoint_file_sha256'].items():
        if hashlib.sha256((checkpoint/filename).read_bytes()).hexdigest() != expected_hash:
            raise ValueError('Inference changed a frozen model artifact')
    output = ROOT/'reports/phase3_test_comparison.json'
    if output.exists() and read(output) != report:
        raise ValueError('Do not replace a different recorded Phase 3 test result')
    save(output,report)
    for name in ['classical','neural','transformer','majority_reference']:
        score=results[name]
        print(f'{name}: test accuracy={score["accuracy"]:.4f}; macro-F1={score["macro_f1"]:.4f}')
    print('No fitting or tuning occurred. Saved',output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--revision',action='store_true',help='Evaluate the frozen post-feedback models separately')
    parser.add_argument('--artifact-dir',help='Read regenerated revised artifacts from a separate output directory')
    parser.add_argument('--transformer',action='store_true',help='Compare the frozen Phase 3 checkpoint with revised baselines')
    args = parser.parse_args()
    if args.transformer:
        if args.revision or args.artifact_dir:
            parser.error('--transformer cannot be combined with baseline revision/output options')
        evaluate_transformer()
    elif args.revision:
        evaluate_revision((ROOT/args.artifact_dir).resolve() if args.artifact_dir else None)
    else:
        if args.artifact_dir:
            parser.error('--artifact-dir requires --revision')
        evaluate()
