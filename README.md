# Science Study Assistant

Ahmad Zabet | CSCI637 | Dr. Maysaa Khalil | Fall 2026

## Current status: Phase 3 release verified, 9 December 2026

**Latest status, 9 December 2026:** Phase 3 training, frozen test comparison, error analysis and reports are complete. BERT-Mini scores 80% accuracy / 0.7551 macro-F1 versus revised LR 77% / 0.7148 and MLP 78% / 0.7293 on the same 100 questions; targets remain unmet. Ahmad published the phase-3 release and both model attachments. Read-only checks verified the public ZIP download, matching checksum file and download link in the tagged README. The standalone report has four pages and the cumulative report ten. Ahmad's personal code explanation and any separate course-portal submission remain unconfirmed. Earlier dated sections preserve historical stages; this status supersedes their pending-publication statements. No post-test model or label changes were made.

## Phase 3 trained-model downloads

**Publication status:** Ahmad published the `phase-3` release on 9 December 2026. Both attachments are public. The ZIP was downloaded and its SHA-256 matched the verified local package; the published checksum file also matched. The tagged README contains the model download link. These checks were read-only; Codex did not publish or modify the release.

- [Phase 3 release page](https://github.com/AhmadZabet/csci637-modern-ai-project/releases/tag/phase-3)
- [Trained BERT-Mini package (ZIP, approximately 40 MB)](https://github.com/AhmadZabet/csci637-modern-ai-project/releases/download/phase-3/phase3-bert-mini.zip)
- [SHA-256 checksum](https://github.com/AhmadZabet/csci637-modern-ai-project/releases/download/phase-3/phase3-bert-mini.zip.sha256)

The package includes the frozen trained weights, tokenizer, training manifest, dependency locks, source attribution, AI disclosure and offline loading instructions. Weight binaries remain outside the repository's code history.

After downloading, verify the ZIP in PowerShell:

```powershell
Get-FileHash -LiteralPath '.\phase3-bert-mini.zip' -Algorithm SHA256
```

Expected SHA-256: `7d6d45681248fde243728f2e201d7aa76efe900889f8c903b027d2136d2bd009`.

Extract the ZIP and follow `phase3-bert-mini/README.txt` for offline inference. The model classifies question subjects; it does not generate science answers. Test performance is 80% accuracy and 0.7551 macro-F1. Package integrity and all 207 validation predictions were checked locally; the verification record is `reports/phase3_package_verification.json`.

Ahmad handled the commit/push and release publication. Public download checks passed. The packaged README and disclosure remain the original snapshots from package preparation; this current document records the later publication status.

## Phase 3 presentation notebook

Open [the executed Phase 3 notebook](notebooks/phase3_transformer_review.ipynb) to review the data splits, training settings, validation history, three-model comparison, confusion matrices, representative errors, a saved-model example and live reproduction on all 100 fixed test questions. Outputs are included for inspection on GitHub. No cell retrains a model or rewrites experiment results.

To run it locally in VS Code, use the Python and Jupyter extensions, install the notebook dependencies, and select `.venv-phase3` as the notebook kernel:

```powershell
.\.venv-phase3\Scripts\python.exe -m pip install -r requirements-notebook-lock.txt
```

The recorded training dependency locks remain unchanged; the notebook lock adds Jupyter execution and plotting support. Tables and plots use committed JSON files. The example and full test reproduction also need the trained checkpoint: use the existing `models/phase3_transformer/best/`, or manually download the release ZIP, verify its checksum and extract it under `models/phase3_transformer/released/` so that `phase3-bert-mini/model/` is inside that folder. Select **Run All** after those steps. The notebook makes no network requests.

All notebook cells were executed with the existing Phase 3 environment and saved checkpoint. Checks confirmed unchanged data, results, weight files and original training dependencies. This verifies the notebook, not a second training run or fresh dependency installation. See `reports/phase3_notebook_verification.json`. The notebook is a post-release local addition; it is not present in the existing `phase-3` tag until Ahmad chooses how to submit this follow-up. No existing tag was moved and no GitHub action was performed.

## Reports and records

| File | Purpose |
|---|---|
| [Phase 2 report](reports/phase2-report.pdf) | Three-page revised experiment, original comparison, provenance and limitations |
| [Phase 3 report](reports/phase3-report.pdf) | Four-page transformer experiment, comparison, error analysis and limitations |
| [Cumulative report](reports/project-report.pdf) | Phase 1: pages 1-3; revised Phase 2: pages 4-6; Phase 3: pages 7-10 |
| [Methodology](reports/methodology.md) | Protocol, targets, model searches and historical decisions |
| [Dataset datasheet](reports/dataset-datasheet.md) | Source, license, sampling, label provenance and known biases |
| [Evaluation](reports/evaluation.md) | Original evaluation, revised scores and confusion matrices |
| [Data preparation](reports/data-preparation.md) | Reproduction instructions and verification scope |
| [AI disclosure](AI_USE.md) | AI contribution and actual human-review status |

The existing four Markdown reports are retained. Historical sections describe earlier stages; the latest revision summaries supersede their pending-data or missing-tag statements. Original scores remain in reports/phase2_test_comparison.json; revised scores are separate in reports/phase2_revision_test.json.

## Reproduce the corrected experiment

From the repository root, using the locked environment:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe src\prepare_data.py
.\.venv\Scripts\python.exe src\prepare_evaluation.py
.\.venv\Scripts\python.exe src\train_revised_baselines.py
.\.venv\Scripts\python.exe src\train_revised_baselines.py --train --output-dir tmp/reproduce-phase2
.\.venv\Scripts\python.exe src\evaluate_baselines.py --revision --artifact-dir tmp/reproduce-phase2
```

Use --skip-download with prepare_data.py if pinned raw data already exists. Use a new empty output folder for each regeneration; recorded results are never silently overwritten. Model files stay local and are ignored by Git. Their regeneration code is included. Training without --train only checks readiness. The standalone PDF documents the same sequence.

The corrected dataset for Phase 3 is data/annotations/phase2_revision_frozen_data.json, containing train and validation arrays with source IDs, questions, subjects and label provenance. Only question is a predictor; subject is the target. data/processed/classification_train.json and classification_validation.json remain the ORIGINAL 186/39 starter subsets, not the expanded inputs. Both original and revised test protocols use data/evaluation/phase1_evaluation_v2.json with the same 100 IDs.

## AI judging and data checks

data/annotations/ai_judge_protocol.json documents the rubric and limits. ai_judge_decisions.json stores proposals, final decisions, reasons, context excerpts and source hashes. classification_expansion.json stores the expanded annotations and exclusions. AI drafts, unresolved decisions and changed-source hashes block training. Human and AI provenance remain distinct. Grids and final settings are in phase2_revision.json.

The source is still SciQ, with cleaned full splits of 11,577 / 1,000 / 1,000 and 12,148 passages. The full dataset is not fully subject-labeled. Supporting passages are for later evidence-grounded retrieval; they are excluded from classifier features. Both models fit the same training-only TF-IDF, and validation/test metrics are unweighted. No revised tuning followed test scoring.

## Verification and submission

Separate-folder retraining and the public output-directory commands reproduced all candidate scores, selections, validation/test predictions and metrics in the same environment. AI draft rejection, source-hash rejection and original-model preservation checks passed. This was not an expert label audit or a fresh environment installation. Details are in reports/phase2_revision_verification.json.

The existing phase-2 tag was verified remotely on 8 December and points to fe5076afceee8b25488538ffe8d3a226c485ae57 (25 November submission). Existing phase-1 and phase-2 tags are unchanged. Correction commit/upload is still pending. Deadline and regular-commit requirements remain historical submission matters; no grade change is claimed.

For historical reproduction, train_classical.py and train_neural.py retain their original 186/39 experiment behavior, and evaluate_baselines.py without --revision scores the original models. Corrected Phase 3 comparisons must use the revised frozen dataset and revised baselines.

## Source and limits

SciQ by Johannes Welbl, Nelson F. Liu and Matt Gardner, *Crowdsourcing Multiple Choice Science Questions* (2017), distributed by AI2. [Dataset](https://huggingface.co/datasets/allenai/sciq). [CC BY-NC 3.0](https://creativecommons.org/licenses/by-nc/3.0/). Derived data retain attribution and noncommercial restrictions. English-only coverage, curation, source errors, label subjectivity, AI self-review and a previously observed test set limit interpretation. Classification scores do not measure science-answer accuracy, retrieval quality or learning outcomes.

## Phase 3 progress

The checked experiment setup is in data/annotations/phase3_experiment.json. Phase 3 uses a separate Python 3.12 environment (.venv-phase3), the pinned BERT-Mini checkpoint, and exactly the corrected Phase 2 splits. Environment and pinned-checkpoint setup checks passed. BERT-Mini is now fine-tuned and validation-selected. Phase 3 test comparison is complete; categorized error analysis, reports and hosted-weight delivery remain unfinished.

### Phase 3 environment and commands

Phase 3 uses Python 3.12 in .venv-phase3, separate from the original Python 3.15 environment. On this machine it was created with the available Codex runtime Python 3.12.16. On another machine install Python 3.12 and use `py -3.12 -m venv .venv-phase3`. Keep both virtual environments ignored by Git.

```powershell
.\.venv-phase3\Scripts\python.exe -m pip install -r requirements-phase3-lock.txt
.\.venv-phase3\Scripts\python.exe src\train_transformer.py
```

The default command checks the frozen revised Phase 2 input hash, loads the pinned pretrained checkpoint, and exercises encoder gradients on two training questions without an optimizer step. It records reports/phase3_setup_check.json. It does not load test questions, fine-tune the model or report accuracy. The new four-class head is initially random; initialization messages are expected.

The completed fine-tuning command is `.\.venv-phase3\Scripts\python.exe src\train_transformer.py --train`. It refuses to overwrite an existing run. Its declared two-learning-rate/six-epoch search selects checkpoints on validation macro-F1, saves the best model under models/phase3_transformer/best and records reports/phase3_validation.json. Weights remain ignored by Git. Test comparison, error analysis, linked trained weights and the Phase 3 report remain separate unfinished steps.

### Phase 3 fine-tuning completed (9 December 2026)

BERT-Mini full fine-tuning completed on the fixed 1,014 training questions. Both declared learning rates ran for six epochs each. The selected checkpoint uses learning rate 5e-05 and epoch 6, with validation accuracy 85.51% and macro-F1 0.8162 on 207 questions. Selection used macro-F1, then accuracy, then the declared iteration order. The saved tokenizer/model reproduce every recorded validation prediction. An encoder parameter probe differs from its pretrained value, confirming encoder fine-tuning. The pinned pretrained checkpoint and original Phase 2 models remain unchanged. No test data was loaded or scored in this step. These validation scores were used for selection and are not final test performance.

The selected model/tokenizer are local under models/phase3_transformer/best and remain ignored by Git. Training history and selection are in reports/phase3_validation.json; checkpoint hashes and verification scope are in reports/phase3_training_verification.json. Next: evaluate the frozen checkpoint on the same 100 test questions alongside the revised LR/MLP baselines, then categorize errors, prepare the Phase 3 report and arrange a trained-weight link.

### Phase 3 fixed-test comparison (9 December 2026)

The validation-selected BERT-Mini checkpoint was scored on the same 100 question IDs, order and subject labels as the revised Phase 2 baselines. Its test accuracy is 80% (80 correct) and macro-F1 is 0.7551, versus LR 77% / 0.7148 and MLP 78% / 0.7293. No fitting, checkpoint selection or tuning occurred during scoring. BERT-Mini has the highest scores on this set, but a two/three-question advantage on 100 curated examples with one seed does not establish robust statistical superiority. The stated 85% accuracy and 0.80 macro-F1 targets remain unmet. Validation accuracy 85.51% was a model-selection result, not its test accuracy.

| Model | Test accuracy | Test macro-F1 |
|---|---:|---:|
| Logistic regression | 77.00% | 0.7148 |
| MLP | 78.00% | 0.7293 |
| BERT-Mini | 80.00% | 0.7551 |

```powershell
.\.venv-phase3\Scripts\python.exe src\evaluate_baselines.py --transformer
```

This reloads and verifies the selected transformer artifacts and validation predictions, checks the fixed test IDs/fingerprint, recomputes archived baseline metrics from their predictions and scores the transformer without training. All model artifacts and the baseline report remain unchanged. Reports are saved in reports/phase3_test_comparison.json, including per-class metrics, confusion matrices, prediction/error IDs, target checks and token-truncation counts. The evaluation script keeps its Phase 2 options; --transformer requires the Phase 3 environment.

Next: categorize mistakes with representative source-linked examples, prepare the 2-4 page Phase 3 report, host/link trained weights and complete submission. No further tuning will use this test set.

### Phase 3 error analysis completed

All 20 BERT-Mini mistakes now have a source-linked primary category and an interpretation in `reports/phase3_error_analysis.json`. Counts: 11 overlapping-subject, four limited-context and five specialized-topic-routing errors. These are AI editorial judgments after scoring, not causal proof or new student approvals. See `reports/evaluation.md` for examples and cross-model comparisons. No test input was truncated. Next: prepare the Phase 3 PDF and cumulative report, then arrange the trained-weight link and submission.


### Phase 3 PDF delivery (9 December 2026)

The standalone `reports/phase3-report.pdf` is four pages. The cumulative `reports/project-report.pdf` is ten pages: the existing six Phase 1-2 pages are preserved, and Phase 3 occupies pages 7-10. Training settings, validation/test distinctions, all three confusion matrices, representative mistakes, reproduction instructions, AI disclosure and delivery limits are included. Page images were inspected for layout and tables. A hosted trained-weight link, personal code explanation and final submission remain outstanding; no score, test label or model was changed.

### Local trained-model package (9 December 2026)

The verified archive is `models/phase3_transformer/delivery/phase3-bert-mini.zip`, with a separate `.zip.sha256` checksum and `README.txt`. It contains the selected trained model, tokenizer, manifest, dependency locks, source attribution, AI disclosure and loading instructions. The archive and weight files stay inside the Git-ignored `models/` directory.

An extracted copy loaded offline and reproduced all 207 recorded validation predictions and metrics. Payload fingerprints and the archive SHA-256 are recorded in `reports/phase3_package_verification.json`. This checks packaging and checkpoint loading, not repeated training. During local packaging, no Git/GitHub action, upload or release was performed. Ahmad subsequently published the release with both assets attached. Public download and checksum checks passed; verified links are listed above.

### Phase 3 publication verification (9 December 2026)

Ahmad published the [phase-3 release](https://github.com/AhmadZabet/csci637-modern-ai-project/releases/tag/phase-3). The public ZIP download is 41,645,172 bytes and matches the verified package SHA-256; its checksum attachment also matches. The phase-3 tagged README includes the download link. Verification evidence is recorded in `reports/phase3_package_verification.json`. Codex used read-only requests and made only local documentation updates. Existing tags and the released package are preserved. Personal explanation of the newer code and any course-portal submission remain unconfirmed.

The notebook's full-test cell runs the frozen checkpoint on all 100 questions and recalculates 80% accuracy and 0.7551 macro-F1 from its new predictions. All predictions and the confusion matrix match the archived run. It verifies the test fingerprint and order first, uses questions only and performs no training, retuning or report rewriting.
