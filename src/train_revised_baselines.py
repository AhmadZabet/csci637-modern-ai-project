"""Check reviewed expansion readiness, then train equally weighted revised baselines."""
import argparse
import hashlib
import json
import warnings
import platform
from pathlib import Path
from importlib.metadata import version
from collections import Counter
from itertools import product

import joblib
from sklearn.exceptions import ConvergenceWarning
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.utils.class_weight import compute_sample_weight
from threadpoolctl import threadpool_limits

from common import ROOT, key, read, save
from train_classical import metrics


def reviewed_data(config):
    """Accept human confirmations or source-linked AI judgments, never AI drafts."""
    rows = []
    pending = []
    ai_allowed = config.get('label_review_policy', {}).get('accept_ai_reviewed', False)
    judgments = read(ROOT / config['label_review_policy']['judge_records']) if ai_allowed else []
    if len({r['id'] for r in judgments}) != len(judgments):
        raise ValueError('Duplicate AI judgment IDs')
    judge_by_id = {r['id']: r for r in judgments}
    accepted_origins = {'human_confirmed': Counter(), 'ai_reviewed': Counter()}
    sources = {s: {r['id']: r for r in read(ROOT / f'data/processed/sciq_{s}.json')}
               for s in ['train', 'validation']}
    for path in config['label_inputs']:
        for annotation in read(ROOT / path):
            is_new = 'proposed_action' in annotation or annotation.get('annotation_status') == 'unlabeled'
            approved = (annotation.get('human_review_status') == 'approved' if is_new
                        else annotation.get('annotation_status') == 'human_confirmed')
            ai_reviewed = (ai_allowed and annotation.get('annotation_status') == 'ai_reviewed'
                           and annotation.get('ai_review_status') in {'accepted', 'excluded'})
            if ai_reviewed:
                source = sources[annotation['split']][annotation['id']]
                expected = hashlib.sha256(json.dumps({k: source[k] for k in ['id','question','correct_answer','support']},
                                          ensure_ascii=False,sort_keys=True).encode()).hexdigest()
                decision = judge_by_id.get(annotation['id'])
                if not decision or decision['source_record_sha256'] != expected or annotation.get('source_record_sha256') != expected:
                    raise ValueError('Missing AI judgment or changed source record')
                action = annotation.get('proposed_action')
                valid = (action == 'exclude' and annotation['ai_review_status'] == 'excluded'
                         and decision['decision'] == 'exclude' and decision['final_subject'] is None)
                valid = valid or (action == 'include' and annotation['ai_review_status'] == 'accepted'
                         and decision['decision'] in {'accept','revise'} and decision['final_subject'] == annotation['subject'])
                if not valid or not decision.get('reason') or decision.get('human_reviewed') is not False:
                    raise ValueError('Inconsistent AI decision/provenance')
            if not (approved or ai_reviewed):
                pending.append(annotation['id'])
                continue
            if annotation.get('proposed_action') == 'exclude':
                continue
            split = annotation['split']
            subject = annotation['subject']
            if subject not in {'Biology', 'Chemistry', 'Physics', 'Earth and Space Science'}:
                raise ValueError('Approved record needs a valid primary subject')
            source = sources[split][annotation['id']]
            origin = 'human_confirmed' if approved else 'ai_reviewed'
            accepted_origins[origin][split] += 1
            rows.append({'id': source['id'], 'split': split, 'question': source['question'], 'subject': subject,
                         'label_provenance': origin})
    if len({r['id'] for r in rows}) != len(rows):
        raise ValueError('Duplicate classification source IDs')
    splits = {s: [r for r in rows if r['split'] == s] for s in sources}
    counts = {s: dict(Counter(r['subject'] for r in data)) for s, data in splits.items()}
    questions = {s: {key(r['question']) for r in data} for s, data in splits.items()}
    if questions['train'] & questions['validation'] or any(len(questions[s]) != len(splits[s]) for s in sources):
        raise ValueError('Repeated or overlapping normalized questions')
    ready = not pending and all(len(splits[s]) >= config['targets'][s] for s in sources)
    classes = ['Biology', 'Chemistry', 'Physics', 'Earth and Space Science']
    ready = ready and all(counts[s].get(c, 0) >= (50 if s == 'train' else 20) for s in sources for c in classes)
    return splits, {'ready': ready, 'eligible_counts': {s: len(v) for s,v in splits.items()},
                    'human_confirmed_counts': dict(accepted_origins['human_confirmed']),
                    'ai_reviewed_counts': dict(accepted_origins['ai_reviewed']),
                    'class_counts': counts, 'pending_review_count': len(pending)}


def balanced_weights(labels):
    """One training-only vector is used unchanged by both model families."""
    return compute_sample_weight(class_weight='balanced', y=labels)


def train(config, splits, output_root=None):
    """Run a post-feedback validation comparison; never load or score test data."""
    output_root = ROOT if output_root is None else output_root
    destination = output_root / 'reports/phase2_revision_validation.json'
    if destination.exists():
        raise ValueError('A revision run already exists; preserve it instead of silently overwriting')
    classes = ['Biology', 'Chemistry', 'Physics', 'Earth and Space Science']
    x = {s: [r['question'] for r in rows] for s,rows in splits.items()}
    y = {s: [r['subject'] for r in rows] for s,rows in splits.items()}
    tfidf_settings = dict(config['tfidf'])
    tfidf_settings['ngram_range'] = tuple(tfidf_settings['ngram_range'])
    vectorizer = TfidfVectorizer(**tfidf_settings)
    x_train = vectorizer.fit_transform(x['train'])
    x_val = vectorizer.transform(x['validation'])
    weights = balanced_weights(y['train'])
    fingerprint = hashlib.sha256(json.dumps(splits,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
    # Save the exact reviewed experiment input before fitting either estimator.
    save(output_root / 'data/annotations/phase2_revision_frozen_data.json', splits)
    specifications = {
        'classical': [({'C': c}, LogisticRegression(C=c, class_weight=None,
                         max_iter=2000, random_state=config['random_seed'])) for c in config['classical_grid']['C']],
        'neural': [({'hidden_units': units,'alpha': alpha}, MLPClassifier(hidden_layer_sizes=(units,),
                         alpha=alpha, solver='lbfgs', activation='relu', early_stopping=False,
                         max_iter=1000, max_fun=15000, random_state=config['random_seed']))
                   for units,alpha in product(config['neural_grid']['hidden_units'],config['neural_grid']['alpha'])],
    }
    output = {'revision_id': config['revision_id'], 'stage': 'post_feedback_validation_only',
              'data_fingerprint': fingerprint, 'sizes': {s: len(v) for s,v in splits.items()},
              'class_counts': {s: dict(Counter(v)) for s,v in y.items()},
              'weighting': config['weighting'], 'sample_weight_sha256': hashlib.sha256(weights.tobytes()).hexdigest(),
              'label_provenance': {s: dict(Counter(r['label_provenance'] for r in rows)) for s,rows in splits.items()},
              'versions': {'python': platform.python_version(), **{p: version(p) for p in ['scikit-learn','numpy','scipy','joblib']}},
              'results': {}}
    for family, candidates in specifications.items():
        history, selected, best_score = [], None, None
        for parameters, model in candidates:
            with warnings.catch_warnings(), threadpool_limits(limits=1):
                warnings.simplefilter('error', ConvergenceWarning)
                model.fit(x_train, y['train'], sample_weight=weights)
            predicted = model.predict(x_val)
            scores = metrics(y['validation'],predicted,classes)
            history.append({'parameters': parameters, 'accuracy': scores['accuracy'], 'macro_f1': scores['macro_f1']})
            print(f'{family} {parameters}: validation accuracy={scores["accuracy"]:.4f}, macro-F1={scores["macro_f1"]:.4f}', flush=True)
            rank = scores['macro_f1'], scores['accuracy']
            if best_score is None or rank > best_score:
                best_score, selected = rank, (parameters,model,scores,predicted)
        parameters,model,scores,predicted = selected
        pipeline = Pipeline([('tfidf',vectorizer),('classifier',model)])
        path = output_root / f'models/phase2_revision/{family}.joblib'
        path.parent.mkdir(parents=True,exist_ok=True)
        joblib.dump(pipeline,path)
        if joblib.load(path).predict(x['validation']).tolist() != predicted.tolist():
            raise RuntimeError('Saved predictions differ')
        output['results'][family] = {'candidate_results': history, 'selected_parameters': parameters,
            'model_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'training': metrics(y['train'],model.predict(x_train),classes),
            'validation': scores, 'predictions': [{'id':r['id'],'true_subject':r['subject'],'predicted_subject':str(p)}
                                                for r,p in zip(splits['validation'],predicted)]}
    save(destination,output)
    print('Saved equally weighted revised validation results. Original models/results unchanged; test not scored.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--train',action='store_true',help='Fit after human/AI review eligibility and class coverage checks')
    parser.add_argument('--output-dir',help='Write regenerated artifacts to a new directory instead of replacing recorded results')
    args = parser.parse_args()
    config = read(ROOT / 'data/annotations/phase2_revision.json')
    splits,status = reviewed_data(config)
    print(json.dumps(status,indent=2))
    if args.train:
        if not status['ready']:
            parser.error('Expanded label review or class coverage is incomplete; training is blocked')
        output_root = (ROOT / args.output_dir).resolve() if args.output_dir else ROOT
        train(config,splits,output_root)
