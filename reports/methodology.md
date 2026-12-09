# Phase 1 methodology and corrections

**Latest status, 9 December 2026:** Phase 3 training, frozen test comparison, error analysis and reports are complete. BERT-Mini scores 80% accuracy / 0.7551 macro-F1 versus revised LR 77% / 0.7148 and MLP 78% / 0.7293 on the same 100 questions; targets remain unmet. Ahmad published the phase-3 release and both model attachments. Read-only checks verified the public ZIP download, matching checksum file and download link in the tagged README. The standalone report has four pages and the cumulative report ten. Ahmad's personal code explanation and any separate course-portal submission remain unconfirmed. Earlier dated sections preserve historical stages; this status supersedes their pending-publication statements. No post-test model or label changes were made.


Student Ahmad Zabet. Correction date 17 November 2026. The original grade was 7.0 out of 10. This ledger responds to the instructor's own Ahmad Zabet section on pages 6 and 7.

| Feedback | Correction and evidence | Remaining student action |
|---|---|---|
| Training and validation need subject labels | Recorded AI-draft labels and reproducible classification subsets added | All 225 subset labels reviewed; expand coverage before relying on model comparisons |
| Missing and understated AI disclosure | AI_USE.md added with specific labeling, review and rewriting disclosure | Read and verify the disclosure |
| Personally verify 100 labels and 16 adaptations | All 100 questions and 16 adaptations approved in chat and recorded | Complete for displayed questions and evidence |
| PDF missing or broken link | PDF report supplied and linked in README | Review the corrected report |
| Missing edge cases | 24 separately scored challenge cases added with expected behavior | Review expected behavior and phrasing |
| Missing phase-1 tag and late status | Existing local and remote tag verified at 6b6a681, dated 4 November 04:31:05 Beirut | Ask instructor to confirm deadline and late status |

The tag evidence supports a clarification request about submission mechanics. The disclosure, PDF and challenge-set corrections support a request to re-evaluate corrected deliverables. Personal verification of the main set is now recorded. Classification-subset label review is complete for all 225 labels. The 24 challenge cases have recorded student approval. No score recovery is guaranteed.

## Acceptance targets

The project adopts these measurable acceptance criteria before Phase 2 training. They are engineering goals to assess later, with no current performance claims.

| Measure | Target | Scoring |
|---|---|---|
| Subject accuracy | At least 85% | Correct primary-subject predictions divided by all scored questions |
| Subject macro-F1 | At least 0.80 | Unweighted average F1 over four subjects |
| QA accuracy | At least 80% | Correct selected answers divided by all 100 main evaluation items |
| Retrieval recall at 5 | At least 90% | Designated source passage in the five distinct retrieved source IDs |
| Answer faithfulness | At least 90% | Substantive answers with all factual claims supported by cited passages |
| Citation traceability | 100% | Cited IDs resolve to the stated source text |
| Missing-evidence handling | At least 90% | Correct abstention or request for details in the controlled no-evidence track |
| Out-of-scope handling | At least 90% | Scope redirection on the out-of-scope track |

Report coverage and abstentions separately. Pure refusals do not increase the faithfulness score. Small challenge tracks give coarse percentages, so always report raw counts. Paraphrases are grouped with their parent questions and are scored separately rather than as independent test samples. No-evidence tests supply an empty context with retrieval disabled, which distinguishes missing context from a retrieval failure.


## Classification rubric and scope

Assign the subject by the knowledge needed to answer. Biology covers living systems, anatomy, ecology and evolution. Chemistry covers substances, bonding, electron configuration and chemical reactions. Physics covers forces, energy, waves, electricity and nuclear processes. Earth and Space Science covers geology, weather and astronomy. Biochemistry boundaries are noted where needed. General Science remains outside the current classifier, with ambiguous examples excluded rather than forced into a class.

The classifier's input must be question text only. Answer keys, review notes and evidence fields must not be model features. Fit only on classification_train.json, select settings on classification_validation.json, and reserve the 100 main questions for final comparison. The labeled starter sample has 186 training and 39 validation records, with AI-drafted labels subsequently approved by Ahmad. Broader annotation remains necessary for reliable model comparisons. No trained-model result is claimed.

## Planned agent and environment

The target users are high-school students, introductory undergraduates and independent learners. The main task is selecting an answer and providing a cited science explanation. Classification is a complementary subject-identification task. PEAS performance covers correct answers, subject labels, evidence retrieval and uncertainty behavior. The environment is a student interacting with the SciQ reference collection. Actuators display answers, explanations, citations and clarification requests. Sensors receive question text, answer choices and retrieved passages. The task is partially observable and sequential, because user intent and future follow-up questions are uncertain.

## Evaluation design

The main 100-item set is curated from the cleaned test split, with source and passage IDs retained. Selection seed 637 produced the initial pool, with 28 replacements and 16 recorded adaptations. It is recall-heavy, supported and Biology-heavy. The added 24 cases are a separately scored challenge set, authored by Codex and approved by Ahmad on 17 November 2026. Paraphrases share evaluation parents. Empty-context no-evidence tests cannot establish retrieval recall. Report each track independently and disclose all review provenance.

## Discussion of the deducted marks

The instructor awarded 2.0/2.0 for cleaning and 1.5/1.5 for the datasheet. Corrections focus on the remaining categories. The targets are now adopted as explicit acceptance criteria with uncertainty-handling measures added. The main set now has recorded personal verification. Evaluation gains also depend on the quality of the separate challenge items, now approved by Ahmad. Report/documentation gains are supported by an actual PDF, a concise current README and a detailed AI disclosure. The existing phase-1 tag can be shown as evidence for reconsideration of the tag comment. A revised grade remains the instructor's decision and late status requires the actual deadline.

## Completed main-set personal review

On 17 November 2026, Ahmad Zabet reviewed the 100 evaluation questions in chat batches, with their choices, proposed labels, answers and relevant supporting evidence. Original and revised content was shown for all 16 adapted items. He approved all 100 labels, answers and evidence, including all 16 adaptations. He explicitly retained Chemistry for item 14 and the existing wording of item 17. The item-level decisions are recorded in data/annotations/ahmad_evaluation_review.json. This records the student review of the displayed material; broader scientific validation of every full source passage was not performed.

Ahmad completed primary-subject review of all 186 training and 39 validation subset labels in chat batches by 24 November 2026. The original AI authorship, individual review dates and interdisciplinary decisions are retained in data/annotations/classification_labels.json. Approval covers the displayed question and answer context for subject labeling, not independent validation of every source answer or full passage. The full cleaned SciQ splits remain only partly labeled; broader annotation and class coverage are needed for reliable model comparisons.

## Phase 2 experiment setup (24 November 2026)

The first Phase 2 step checks the reviewed classification data and fixes the comparison protocol. No baseline has been trained or scored yet. The machine-readable setup, source IDs and SHA-256 fingerprints of model-relevant fields are in data/annotations/phase2_experiment.json. Future training should verify these fingerprints before fitting; any dataset revision must be documented before final test scoring.

| Subject | Training | Validation | Test |
|---|---:|---:|---:|
| Biology | 110 | 23 | 44 |
| Chemistry | 27 | 4 | 19 |
| Physics | 26 | 7 | 19 |
| Earth and Space Science | 23 | 5 | 18 |
| Total | 186 | 39 | 100 |

All sets have unique IDs and normalized question keys, no empty questions and no cross-split normalized question overlap. This is an exact-text check, not a semantic leakage guarantee. Training and validation subject labels have recorded student approval. The existing curated 100-question evaluation supplies test subject labels; its answer-generation fields will not be used as classifier inputs.

Use question text as input and subject as target. Compare TF-IDF plus logistic regression against TF-IDF plus an MLP neural baseline, with the same representation settings. Fit the vocabulary and IDF on training questions only. Use seed 637 and retain the existing source splits. Record the candidate hyperparameter grid before training, select on validation macro-F1, break ties by accuracy and then simplicity, and evaluate selected models on the test set after tuning. Preserve the same test set for Phase 3. Do not use test scores for further tuning.

Report accuracy, macro-F1, per-class precision/recall/F1/support and a confusion matrix, alongside a training-majority dummy reference. The 186/39 training/validation subsets are small and imbalanced: only four validation examples are Chemistry. Initial experiments are feasible, but broader reviewed annotation is advisable before strong model-comparison claims. No model result or target achievement is asserted.

## Phase 2 classical baseline: validation results

On 24 November 2026, src/train_classical.py trained six TF-IDF plus logistic regression candidates, using only the fixed 186 training questions. The six settings were recorded before training: C in {0.1, 1, 10} and class_weight in {None, balanced}. TF-IDF uses word unigrams and bigrams, at most 5,000 features, min_df=1 and sublinear term frequency. Vocabulary and IDF are fitted within the training pipeline only. Selection uses validation macro-F1, then accuracy, then the declared grid order. Convergence warnings fail the run rather than silently accepting an unfinished fit.

Selected parameters: `{"C": 0.1, "class_weight": "balanced"}`. Validation set: 39 questions.

| Model | Validation accuracy | Validation macro-F1 |
|---|---:|---:|
| Logistic regression | 66.67% | 0.5412 |
| Training-majority reference | 58.97% | 0.1855 |

| Subject | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| Biology | 0.704 | 0.826 | 0.760 | 23 |
| Chemistry | 0.500 | 0.500 | 0.500 | 4 |
| Physics | 0.571 | 0.571 | 0.571 | 7 |
| Earth and Space Science | 1.000 | 0.200 | 0.333 | 5 |

Validation confusion matrix; rows are true labels, columns are predictions:

| True / predicted | Biology | Chemistry | Physics | Earth and Space Science |
|---|---:|---:|---:|---:|
| Biology | 19 | 1 | 3 | 0 |
| Chemistry | 2 | 2 | 0 | 0 |
| Physics | 2 | 1 | 4 | 0 |
| Earth and Space Science | 4 | 0 | 0 | 1 |

These are validation results used for selection, not final test results or evidence of a neural-model comparison. The test records were not loaded by the training script. With 39 validation cases, each question changes accuracy by about 2.56 percentage points. Minority-class estimates are especially uncertain. No additional tuning was performed after viewing these results. Candidate scores, individual validation predictions, environment versions and fingerprints are in reports/phase2_classical_validation.json. The pipeline is saved locally as models/classical.joblib, which is ignored by Git and can be regenerated using the locked environment. Reloading the saved model reproduced all validation predictions. The neural baseline, final test comparison and cumulative Phase 2 PDF section remain unfinished.

## Phase 2 neural baseline: validation comparison

On 24 November 2026, src/train_neural.py trained six predeclared MLP candidates using the same training-only TF-IDF settings, fixed split fingerprints and seed 637 as the classical baseline. The network has one ReLU hidden layer (16 or 32 neurons), a four-class softmax output and L-BFGS optimization. L2 alpha was searched in {1.0, 0.1, 0.01}. The search was recorded after observing classical validation scores but before any neural fitting. No test results were used. Early stopping is disabled, so no extra internal holdout reduces the 186 training examples. Convergence warnings fail the run.

Both searches contain six candidates selected by validation macro-F1, then accuracy, with the declared simplicity tie-break. The classical search includes class weighting, whereas the neural search has no sample weighting; the comparison therefore covers the selected complete pipelines rather than isolating architecture alone. It also uses only one random seed. Source: https://scikit-learn.org/stable/modules/generated/sklearn.neural_network.MLPClassifier.html.

Selected MLP: `{"hidden_units": 32, "alpha": 0.01}`.

| Model | Validation accuracy | Validation macro-F1 |
|---|---:|---:|
| Logistic regression | 66.67% | 0.5412 |
| MLP | 64.10% | 0.3987 |
| Training-majority reference | 58.97% | 0.1855 |

MLP per-subject validation results:

| Subject | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| Biology | 0.656 | 0.913 | 0.764 | 23 |
| Chemistry | 0.333 | 0.250 | 0.286 | 4 |
| Physics | 0.750 | 0.429 | 0.545 | 7 |
| Earth and Space Science | 0.000 | 0.000 | 0.000 | 5 |

MLP validation confusion matrix; rows=true, columns=predicted:

| True / predicted | Biology | Chemistry | Physics | Earth and Space Science |
|---|---:|---:|---:|---:|
| Biology | 21 | 1 | 1 | 0 |
| Chemistry | 3 | 1 | 0 | 0 |
| Physics | 3 | 1 | 3 | 0 |
| Earth and Space Science | 5 | 0 | 0 | 0 |

The selected MLP's training accuracy is 100.00%, versus 64.10% on validation. This gap is consistent with overfitting on the small training sample, but does not establish its cause. Logistic regression is stronger on this validation set. These validation scores were used for selection and are not final performance estimates. No additional settings were tried after viewing these results. Both selected settings are now recorded in the experiment setup.

Candidate results, iteration counts, training loss, environment versions and validation predictions are in reports/phase2_neural_validation.json. The saved pipeline is models/neural.joblib (ignored by Git, reproducible from code). The neural script reuses load_split and metrics from train_classical.py without running classical training. The test set remains unscored. Next: verify and evaluate both selected pipelines on the reserved test set, then update the cumulative PDF with the complete Phase 2 comparison.


## Phase 2 final test outcome

| Model | Test accuracy | Test macro-F1 |
|---|---:|---:|
| Logistic regression | 53.00% | 0.4104 |
| MLP | 53.00% | 0.3561 |
| Training-majority reference | 44.00% | 0.1528 |

The 100 fixed test questions were evaluated after validation selection, without further fitting or tuning. Both subject-classification acceptance targets remain unmet. Full per-class scores, confusion matrices and error counts are in reports/evaluation.md; exact predictions and artifact hashes are in reports/phase2_test_comparison.json. The baselines and test set are retained for Phase 3. The cumulative PDF now includes the three-page Phase 2 section. Phase 2 commit/upload and release-tag actions remain pending.


## Phase 2 submission checklist (24 November 2026)

- [x] Classical model trained and evaluated.
- [x] Neural baseline trained and evaluated.
- [x] Training/validation/test protocol, source IDs, seed and fingerprints documented.
- [x] Metrics comparison, per-class scores and confusion matrices reported.
- [x] Trained-model regeneration code and exact dependencies available.
- [x] README reproduction instructions updated.
- [x] Three-page Phase 2 section included in the cumulative PDF (pages 4-6).
- [x] AI-tool disclosure updated.
- [x] Separate-folder retraining reproduced model selection and predictions.
- [ ] Phase 2 changes committed and uploaded.
- [ ] Release tagged phase-2; deadline compliance confirmed.
- [ ] Regular commits throughout Phase 2 evidenced in Git history (none found at the local check).

The modeling and local report work is prepared. Submission completion and deadline compliance are separate. Classification targets remain unmet, as reported; the models are retained without test-driven retuning for Phase 3 comparison.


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

## Phase 3 setup (9 December 2026)

Phase 3 will fine-tune the compact pretrained BERT-Mini encoder (prajjwal1/bert-mini, four layers, hidden size 256) for the same four-subject classification task. The exact pretrained revision is pinned in data/annotations/phase3_experiment.json. Its model card declares MIT licensing. The selected model fits local CPU training; the laptop has about 16 GB RAM and no detected CUDA GPU.

The original Python 3.15 Phase 2 environment is retained. Phase 3 uses a separate Python 3.12 .venv-phase3 environment because Windows PyTorch currently supports Python 3.10-3.14. Dependency installation is in progress; no transformer has been trained or evaluated yet.

The frozen expanded training/validation inputs remain 1,014/207, with the same data fingerprint as the corrected baselines. Only question text is an input. Both the 100 test IDs and the baseline comparison report remain unchanged. Full encoder fine-tuning will compare learning rates 2e-5 and 5e-5 over six epochs each, with seed 637, batch size 16, max length 128, AdamW, 0.01 weight decay, 10% linear warmup and gradient clipping at 1.0. Training-only class-balanced weights match the revised baselines. Checkpoint selection uses validation macro-F1 then accuracy, with the declared iteration-order tie break. Test questions are excluded from training and tuning.

Remaining work: compatible environment and model download, fine-tuning, three-model comparison, categorized error analysis with examples, linked model weights, a 2-4 page Phase 3 report, disclosure/reproduction instructions, regular progress commits and phase-3 release tagging. No performance target achievement, code-review completion or hosted weight link is asserted at setup.


### Phase 3 setup verification

The separate Python 3.12 environment and exact dependencies are recorded in requirements-phase3-lock.txt. The pinned pretrained BERT-Mini checkpoint loaded successfully. A two-training-question forward/backward check produced finite nonzero encoder gradients while leaving encoder parameters unchanged; no optimizer update or test access occurred. The new four-label head is randomly initialized. Actual package versions, parameter counts and pretrained-file hashes are recorded in reports/phase3_setup_check.json and the experiment setup. The training script is prepared but full fine-tuning has not started.


## Phase 3 fine-tuning and validation selection (9 December 2026)

BERT-Mini full fine-tuning completed on the fixed 1,014 training questions. Both declared learning rates ran for six epochs each. The selected checkpoint uses learning rate 5e-05 and epoch 6, with validation accuracy 85.51% and macro-F1 0.8162 on 207 questions. Selection used macro-F1, then accuracy, then the declared iteration order. The saved tokenizer/model reproduce every recorded validation prediction. An encoder parameter probe differs from its pretrained value, confirming encoder fine-tuning. The pinned pretrained checkpoint and original Phase 2 models remain unchanged. No test data was loaded or scored in this step. These validation scores were used for selection and are not final test performance.

| Learning rate | Epoch | Weighted training loss | Validation accuracy | Validation macro-F1 |
|---|---:|---:|---:|---:|
| 2e-05 | 1 | 1.3852 | 55.07% | 0.3771 |
| 2e-05 | 2 | 1.3005 | 69.57% | 0.6350 |
| 2e-05 | 3 | 1.1670 | 74.40% | 0.6972 |
| 2e-05 | 4 | 1.0357 | 75.36% | 0.6939 |
| 2e-05 | 5 | 0.9373 | 79.23% | 0.7452 |
| 2e-05 | 6 | 0.8949 | 80.19% | 0.7559 |
| 5e-05 | 1 | 1.3611 | 69.08% | 0.6051 |
| 5e-05 | 2 | 1.0568 | 79.71% | 0.7461 |
| 5e-05 | 3 | 0.7205 | 82.13% | 0.7771 |
| 5e-05 | 4 | 0.5460 | 83.09% | 0.7904 |
| 5e-05 | 5 | 0.4514 | 85.02% | 0.8090 |
| 5e-05 | 6 | 0.4038 | 85.51% | 0.8162 |

Selected-checkpoint validation results by subject:

| Subject | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| Biology | 0.914 | 0.960 | 0.937 | 100 |
| Chemistry | 0.757 | 0.757 | 0.757 | 37 |
| Physics | 0.771 | 0.771 | 0.771 | 35 |
| Earth and Space Science | 0.867 | 0.743 | 0.800 | 35 |

These results use the same mixed human/AI labels and frozen data as the revised baselines. Pretrained representations differ from TF-IDF, and input questions are truncated to 128 tokens when needed. A single seed and the small curated validation/test datasets limit conclusions. Reload verification is not a full repeated transformer-training reproduction. Final three-model test comparison, error analysis, model-weight hosting and the Phase 3 PDF are pending.


## Phase 3 frozen test scoring

The validation-selected BERT-Mini checkpoint was scored on the same 100 question IDs, order and subject labels as the revised Phase 2 baselines. Its test accuracy is 80% (80 correct) and macro-F1 is 0.7551, versus LR 77% / 0.7148 and MLP 78% / 0.7293. No fitting, checkpoint selection or tuning occurred during scoring. BERT-Mini has the highest scores on this set, but a two/three-question advantage on 100 curated examples with one seed does not establish robust statistical superiority. The stated 85% accuracy and 0.80 macro-F1 targets remain unmet. Validation accuracy 85.51% was a model-selection result, not its test accuracy.

| Model | Test accuracy | Test macro-F1 |
|---|---:|---:|
| Logistic regression | 77.00% | 0.7148 |
| MLP | 78.00% | 0.7293 |
| BERT-Mini | 80.00% | 0.7551 |

The inference-only evaluation verified all frozen checkpoint-file hashes before and after scoring, reproduced the validation predictions/metrics, matched all 100 test IDs and true labels to the archived revised baselines, and checked normalized question separation from training/validation. Baseline scores were recomputed from archived predictions. No checkpoint/optimizer updates occurred. Original and revised Phase 2 reports remain separate and unchanged.

## Phase 3 error analysis (9 December 2026)

All 20 BERT-Mini mistakes were inspected using their questions, fixed reference labels and supporting source context. Categories are post-test Codex editorial interpretations, not independently validated causes. Each error has one primary category; conceptual overlap is possible. No test label, question, prediction, model or score was changed.

| Primary category | Transformer errors |
|---|---:|
| limited subject context | 4 |
| specialized topic routing | 5 |
| overlapping subject content | 11 |

The overlapping-subject category covers questions containing cross-disciplinary concepts. Limited-context items omit the subject frame supplied by their passage. Specialized-topic routing records misclassification despite a domain term, without proving the model lacks that vocabulary. Machine-readable definitions, all 20 explanations, source IDs and baseline predictions are in `reports/phase3_error_analysis.json`.

Representative examples:

| Evaluation ID | Question | Fixed reference → BERT-Mini | Interpretation |
|---|---|---|---|
| sciq_test_00076 | The lens and other parts of the eye work together to focus a real image on what eye structure? | Biology → Physics | Anatomy and optics overlap; both baselines predict Biology. |
| sciq_test_00036_adapted_v2 | In which unit is heat energy measured? | Chemistry → Physics | The question omits the passage's chemical-reaction context. Ahmad's retained Chemistry reference is unchanged; all three models predict Physics. |
| sciq_test_00234 | A solenoid wrapped around a bar of iron or other ferromagnetic material forms what? | Physics → Chemistry | Electromagnetism is routed to Chemistry; both baselines predict Earth and Space Science. No causal attribution is established. |

There are 13 questions all three models misclassify. BERT-Mini misclassifies 7 questions that both baselines classify correctly, and correctly classifies 9 questions both baselines miss. These intersections describe different error sets; the net accuracy advantage does not mean every baseline mistake was fixed.

Earth and Space Science contributes 9 of the 20 transformer errors; six of its 18 test questions are predicted as Physics. Biology contributes four errors, Chemistry five and Physics two. No test question exceeded 128 tokens, so truncation does not explain the observed test mistakes. Classifier inference used questions only; answers and passages were consulted solely for this analysis. The 85% accuracy and 0.80 macro-F1 targets remain unmet. Error analysis is complete; Phase 3 PDF delivery, a trained-weight link and submission remain pending. No further tuning uses this test set.


### Phase 3 PDF delivery (9 December 2026)

The standalone `reports/phase3-report.pdf` is four pages. The cumulative `reports/project-report.pdf` is ten pages: the existing six Phase 1-2 pages are preserved, and Phase 3 occupies pages 7-10. Training settings, validation/test distinctions, all three confusion matrices, representative mistakes, reproduction instructions, AI disclosure and delivery limits are included. Page images were inspected for layout and tables. A hosted trained-weight link, personal code explanation and final submission remain outstanding; no score, test label or model was changed.

### Phase 3 publication verification (9 December 2026)

Ahmad published the [phase-3 release](https://github.com/AhmadZabet/csci637-modern-ai-project/releases/tag/phase-3). The public ZIP download is 41,645,172 bytes and matches the verified package SHA-256; its checksum attachment also matches. The phase-3 tagged README includes the download link. Verification evidence is recorded in `reports/phase3_package_verification.json`. Codex used read-only requests and made only local documentation updates. Existing tags and the released package are preserved. Personal explanation of the newer code and any course-portal submission remain unconfirmed.
