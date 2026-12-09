# Data preparation and verification

**Latest status, 9 December 2026:** Phase 3 training, frozen test comparison, error analysis and reports are complete. BERT-Mini scores 80% accuracy / 0.7551 macro-F1 versus revised LR 77% / 0.7148 and MLP 78% / 0.7293 on the same 100 questions; targets remain unmet. Ahmad published the phase-3 release and both model attachments. Read-only checks verified the public ZIP download, matching checksum file and download link in the tagged README. The standalone report has four pages and the cumulative report ten. Ahmad's personal code explanation and any separate course-portal submission remain unconfirmed. Earlier dated sections preserve historical stages; this status supersedes their pending-publication statements. No post-test model or label changes were made.


Ahmad Zabet | CSCI637 | Updated 17 November 2026

## Current pipeline

Run using the project environment from the repository root.

```powershell
.\.venv\Scripts\python.exe src\prepare_data.py --skip-download
.\.venv\Scripts\python.exe src\prepare_evaluation.py
```

Omit --skip-download when raw files are missing. The source revision is pinned in data/source_version.json, and requirements-lock.txt records the tested package versions. common.py supplies shared path, JSON and text helpers.

prepare_data.py saves cleaned train, validation and test splits, distinct passages, removal reasons, unresolved answer groups and raw hashes. It also applies data/annotations/classification_labels.json to generate classification_train.json and classification_validation.json. These subsets have AI-drafted subject labels subsequently reviewed and approved by Ahmad. prepare_evaluation.py rebuilds the fixed 100-item evaluation from source records and recorded annotations. It does not create personal verification.

## Cleaning outcome

All original records are accounted for. The cleaned split sizes are 11,577, 1,000 and 1,000. There are 12,148 unique passages. Training excludes 19 held-out overlaps, 54 ordinary duplicates, 3 reviewed duplicates and 26 records awaiting answer review. Missing support is retained and marked when other fields are usable. Normalized question matching ignores case and extra whitespace.

## Verification on 17 November

Both current scripts ran successfully in a separate directory using copies of pinned raw data and annotation inputs. Ten regenerated JSON outputs matched current project values. Classification question keys were checked against each other and against the test evaluation. All 100 main items have unique IDs and valid answer choices and passage references. The 24 challenge cases have the expected 10/8/6 track distribution, and paraphrase source IDs, answers and evidence match their parent evaluation items. All 100 personal-review entries now contain student confirmations, including all 16 adaptations.

Full results are in feedback-verification.json. This technical verification does not certify scientific label quality. An earlier fresh-environment run reproduced the previous eight-script pipeline and 22 historical artifacts byte for byte. After simplification, the current pipeline uses three Python files. Historical verification files refer to their dated versions.

## Submission evidence

The remote phase-1 tag was verified on 17 November. The tag object is 440a223225d536c2a15fe68b4b2904192a2e5f64 and the referenced commit is 6b6a681272bd921292963c42b187d929dff24471. The local annotated tag records 4 November 2026 at 04:31:05 Beirut time. No tag was moved or recreated. The exact deadline and instructor's late-status decision remain to be confirmed. The correction work is local and requires submission after review.

## Remaining prerequisites

Ahmad completed verification of the 100 main labels and 16 adapted questions. Review of all 186 training and 39 validation subset labels is complete; deadline confirmation remains required. All 24 challenge cases were approved by Ahmad on 17 November 2026. The 186/39 labeled subsets are starter data. The full cleaned training and validation splits are not fully annotated, and the small class counts require broader annotation for reliable baseline experiments.

Ahmad completed primary-subject review of all 186 training and 39 validation subset labels in chat batches by 24 November 2026. The original AI authorship, individual review dates and interdisciplinary decisions are retained in data/annotations/classification_labels.json. Approval covers the displayed question and answer context for subject labeling, not independent validation of every source answer or full passage. The full cleaned SciQ splits remain only partly labeled; broader annotation and class coverage are needed for reliable model comparisons.


## Phase 2 reproduction verification (24 November 2026)

A separate folder received copies of the three baseline scripts, common.py, fixed experiment setup, reviewed classification train/validation records and fixed evaluation records. Using the existing project environment, it ran train_classical.py, train_neural.py and evaluate_baselines.py. Both six-candidate searches, chosen parameters, validation metrics/predictions, test metrics/predictions, error IDs and data fingerprints matched the project results exactly. This verifies a separate working directory using the same installed environment, not a fresh dependency installation.

Serialized model hashes differed on retraining although predictions and metrics matched. The evaluation repeat check was corrected to verify fixed data, selected settings and identical results while preserving the original comparison and its original artifact hashes. A reproduction run using the original saved comparison and regenerated models passed. Changed results or data are rejected rather than replacing the historical baseline. The report records observed software versions; cross-platform numerical identity is not guaranteed.

The cumulative PDF was rendered and visually checked on all six pages; Phase 1 and Phase 2 each occupy three pages. There are still four Markdown files in reports/. Local Git history had no Phase 2 commits or phase-2 tag at the submission check. The technical checklist and outstanding submission items are in reports/methodology.md.


## Phase 2 instructor-feedback corrections (8 December 2026)

Verified on 8 December 2026: the phase-2 tag is present on GitHub and points to submission commit fe5076afceee8b25488538ffe8d3a226c485ae57 (25 November 2026, 01:39:00 Beirut). The annotated tag time is 01:39:29. The earlier missing-commit/tag statement was stale. The local history shows one Phase 2 submission commit, which does not establish regular commits throughout the phase. Deadline compliance remains a separate instructor decision. Existing release tags are unchanged.

The separate reports/phase2-report.pdf contains the original three-page Phase 2 experiment and a dated correction-status page. The cumulative report is retained. Original metrics and provenance are unchanged.

Data expansion targets at least 1,000 reviewed training and 200 reviewed validation questions, retaining the 225 original reviewed labels. The initial additional queue has 814 training and 161 validation records, selected randomly within original cleaned splits with fixed seeds. AI draft labels and proposed exclusions are in data/annotations/classification_expansion.json; batch 1 has 96 proposed labels and four proposed exclusions, all pending Ahmad review. Exclusions will need replacements. This is not full-dataset annotation or a completed data fix.

src/train_revised_baselines.py checks readiness by default and trains only with --train after explicit label approvals, target sizes and minimum class coverage. Both revised models receive the identical balanced training-sample weights; logistic regression has class_weight=None to avoid double weighting. TF-IDF uses only training questions, and validation scores stay unweighted. Candidate grids were recorded before revision fitting. No revised performance result exists yet. Run `.\.venv\Scripts\python.exe src\train_revised_baselines.py` to see review readiness.

The original test IDs remain fixed. Prior test scores have already been observed, so future revised test scores must be labeled post-feedback follow-up results. The original baselines remain available. Phase 3 should use the same expanded reviewed train/validation sets as the revised baselines.

A personal code-explanation checklist is prepared in data/annotations/ahmad_phase2_code_review.json and remains pending. No student understanding or approval of new labels/code is inferred. Remaining corrections: approve labels/exclusions in batches of 100, add replacements and class coverage as needed, run the revised fair comparison, explain the code, and update the report with actual outcomes before Phase 3.


## Completed AI-review expansion and fair comparison (8 December 2026)

The 8 December correction now uses 1,014 training and 207 validation questions, with 100 unchanged test questions. Training provenance: 653 recorded human-confirmed labels and 361 AI-reviewed labels. Validation provenance: 39 human-confirmed and 168 AI-reviewed. Both revised models receive the same training-only balanced sample weights. Revised test results are LR 77% accuracy / 0.7148 macro-F1 and MLP 78% / 0.7293, compared with original 53% / 0.4104 and 53% / 0.3561. Targets remain unmet. The prior test was already observed, so these are post-feedback results.

AI review was performed directly by Codex in this chat: question-first proposals followed by source-context self-review, not a separate independent model/API. The ledger contains 570 judgments (520 accepts, nine revised subjects, 41 exclusions); 74 expansion exclusions include 33 earlier student-approved exclusions. Existing approvals are preserved; new AI decisions are not attributed to Ahmad. No new formal manual accuracy audit was performed or 200-item-compliance claim inferred. Stored labels and judgments are reproducible editorial inputs, not expert ground truth. Ahmad reported the classroom allowance for AI judging; no written policy was independently retrieved.

| Model | Validation accuracy | Validation macro-F1 | Revised test accuracy | Revised test macro-F1 |
|---|---:|---:|---:|---:|
| Logistic regression | 73.91% | 0.6789 | 77.00% | 0.7148 |
| MLP | 73.43% | 0.6752 | 78.00% | 0.7293 |

The same inverse-frequency sample-weight vector was passed to both estimators; LR class_weight=None prevents double weighting. Grids were declared before revised fitting, and selection used validation macro-F1. No refit or test-driven changes followed selection. Original model hashes and results remain intact.

The revised frozen train/validation arrays are in data/annotations/phase2_revision_frozen_data.json. Full class counts and provenance are in reports/phase2_revision_validation.json. Per-class scores, confusion matrices and every prediction are in reports/phase2_revision_test.json. The AI ledger and protocol are separate annotation records.

Separate-folder and public-output-directory reproduction checks passed, including unchanged original model hashes, AI-draft rejection and source-hash mismatch rejection. The locked environment was reused; no fresh dependency installation or expert label audit was performed. See reports/phase2_revision_verification.json and README.md for commands. The latest separate and cumulative PDFs reflect this revision. Ahmad code explanation and correction commit/upload remain pending before Phase 3.


## Phase 3 setup verification (9 December 2026)

Phase 3 reuses exactly the revised frozen 1,014 training / 207 validation inputs. Their canonical JSON fingerprint matches both corrected Phase 2 reports. The 100 test IDs remain fixed and were not loaded by the setup check. Separate Python 3.12 dependencies avoid changing the Phase 2 Python 3.15 environment. BERT-Mini is pinned to revision 5e123abc2480f0c4b4cac186d3b3f09299c258fc. Pretrained config, vocabulary and checkpoint hashes are recorded. The model/tokenizer and encoder-gradient check passed without an optimizer update. This is an environment/model-loading check, not a completed fine-tuning experiment or reproduction of future Phase 3 results.


## Phase 3 training verification (9 December 2026)

BERT-Mini full fine-tuning completed on the fixed 1,014 training questions. Both declared learning rates ran for six epochs each. The selected checkpoint uses learning rate 5e-05 and epoch 6, with validation accuracy 85.51% and macro-F1 0.8162 on 207 questions. Selection used macro-F1, then accuracy, then the declared iteration order. The saved tokenizer/model reproduce every recorded validation prediction. An encoder parameter probe differs from its pretrained value, confirming encoder fine-tuning. The pinned pretrained checkpoint and original Phase 2 models remain unchanged. No test data was loaded or scored in this step. These validation scores were used for selection and are not final test performance.

Checks covered all 12 declared epoch/learning-rate combinations, finite weighted training losses, selection-rule agreement, saved-model/tokenizer reload, recomputed validation metrics, class-weight formula, encoder changes, and unchanged original model/checkpoint hashes. No full repeat training run or Phase 3 test evaluation occurred. Checkpoint-file SHA-256 values are recorded for the next evaluation step.


## Phase 3 test-comparison checks

Checkpoint hashes, saved validation predictions, frozen input fingerprints, cross-split normalized question separation, all 100 baseline/test IDs and labels, archived baseline metric recomputation, confusion-matrix totals and error counts passed. Transformer test scores are 80% accuracy / 0.7551 macro-F1. The evaluator performed inference only. It reused the declared 128-token cap and recorded truncation flags for later error analysis.


### Phase 3 PDF delivery (9 December 2026)

The standalone `reports/phase3-report.pdf` is four pages. The cumulative `reports/project-report.pdf` is ten pages: the existing six Phase 1-2 pages are preserved, and Phase 3 occupies pages 7-10. Training settings, validation/test distinctions, all three confusion matrices, representative mistakes, reproduction instructions, AI disclosure and delivery limits are included. Page images were inspected for layout and tables. A hosted trained-weight link, personal code explanation and final submission remain outstanding; no score, test label or model was changed.

### Phase 3 publication verification (9 December 2026)

Ahmad published the [phase-3 release](https://github.com/AhmadZabet/csci637-modern-ai-project/releases/tag/phase-3). The public ZIP download is 41,645,172 bytes and matches the verified package SHA-256; its checksum attachment also matches. The phase-3 tagged README includes the download link. Verification evidence is recorded in `reports/phase3_package_verification.json`. Codex used read-only requests and made only local documentation updates. Existing tags and the released package are preserved. Personal explanation of the newer code and any course-portal submission remain unconfirmed.
