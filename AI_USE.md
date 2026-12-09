# AI Tool Disclosure

**Student:** Ahmad Zabet  
**AI tool:** OpenAI Codex

OpenAI Codex assisted with clarifying concepts, writing and debugging preparation code, inspecting and cleaning SciQ, drafting the task definition and documentation, assigning subject labels, selecting evaluation candidates, reviewing answers against supporting passages, and preparing the report.

During evaluation preparation, Codex replaced 28 candidates and adapted 16 questions or answer-choice sets. Original wording, source IDs, and change logs are retained for traceability.

Codex also drafted the classification subset labels and 24 additional challenge cases covering paraphrased questions, insufficient evidence, and out-of-scope requests.

The earlier brief disclosure did not fully describe this assistance. This statement provides the additional detail requested in the instructor’s feedback.

On 17 November 2026, Ahmad Zabet reviewed the 100 evaluation questions in chat batches, with their choices, proposed labels, answers and relevant supporting evidence. Original and revised content was shown for all 16 adapted items. He approved all 100 labels, answers and evidence, including all 16 adaptations. He explicitly retained Chemistry for item 14 and the existing wording of item 17. The item-level decisions are recorded in data/annotations/ahmad_evaluation_review.json. This records the student review of the displayed material; broader scientific validation of every full source passage was not performed.

Ahmad Zabet is responsible for understanding, reviewing, and verifying the submitted work.

The classification subset labels were AI-drafted and subsequently reviewed and approved by Ahmad. Ahmad approved all 24 AI-drafted challenge cases in chat on 17 November 2026 after seeing the prompts, answers or expected behavior, labels and evidence summaries.


On 17 November 2026, Ahmad approved the primary subject labels of all 39 validation-subset questions after viewing their question and dataset-answer context in chat. He retained Biology for the catalysis-in-organisms item, with Chemistry recorded as an overlap. This approval covers subject labels. The 186 training-subset labels were subsequently reviewed and approved by 24 November 2026.

Ahmad completed primary-subject review of all 186 training and 39 validation subset labels in chat batches by 24 November 2026. The original AI authorship, individual review dates and interdisciplinary decisions are retained in data/annotations/classification_labels.json. Approval covers the displayed question and answer context for subject labeling, not independent validation of every source answer or full passage. The full cleaned SciQ splits remain only partly labeled; broader annotation and class coverage are needed for reliable model comparisons.


For Phase 2 on 24 November 2026, Codex checked the fixed classification splits, drafted the experiment protocol and classical training code, installed dependencies, ran the predeclared validation search, and recorded its metrics and documentation. These actions do not assert student review of the new code or scientific validation of model predictions. The test set has not been scored at this stage.


For the Phase 2 neural step on 24 November 2026, Codex drafted and ran the predeclared six-candidate MLP search, reused the classical data and metric helpers, saved validation predictions and the model, and documented the observed comparison. The test set remains unscored. Student explanation and review of this new code have not been asserted.


For the Phase 2 fixed-test step on 24 November 2026, Codex wrote and ran the evaluation script for the validation-selected baselines, verified model/data provenance, and documented final classification scores, confusion matrices and errors. No further fitting or tuning was performed from the test results. Earlier statements about the unscored test set describe the prior training stages.


For Phase 2 reporting and verification, Codex reproduced the training and evaluation in a separate folder using the same project environment, corrected a serialized-artifact reproduction check, and drafted and rendered the three-page Phase 2 section of the cumulative PDF. The submission checklist reflects the observed Git status; no Phase 2 upload, release tag, student code review or grade outcome is asserted.


On 8 December 2026, in response to Phase 2 instructor feedback, Codex verified the existing remote release tag, corrected stale submission records, extracted a standalone Phase 2 report with a dated correction-status page, selected additional train/validation candidates without model/test-error selection, drafted the first 100 subject/exclusion decisions, and prepared revised training code with identical training-only class-balancing weights for both models. All new label decisions and Ahmad's Phase 2 code explanation remain pending. The user requested review batches of 100. The revised training code is gated on explicit label approval and sufficient data/class coverage; no revised models or scores have been produced. Original AI authorship and original experiment results remain on record.


## Switch to AI-as-judge and completed revision, 8 December 2026

AI review was performed directly by Codex in this chat: question-first proposals followed by source-context self-review, not a separate independent model/API. The ledger contains 570 judgments (520 accepts, nine revised subjects, 41 exclusions); 74 expansion exclusions include 33 earlier student-approved exclusions. Existing approvals are preserved; new AI decisions are not attributed to Ahmad. No new formal manual accuracy audit was performed or 200-item-compliance claim inferred. Stored labels and judgments are reproducible editorial inputs, not expert ground truth. Ahmad reported the classroom allowance for AI judging; no written policy was independently retrieved.

The 8 December correction now uses 1,014 training and 207 validation questions, with 100 unchanged test questions. Training provenance: 653 recorded human-confirmed labels and 361 AI-reviewed labels. Validation provenance: 39 human-confirmed and 168 AI-reviewed. Both revised models receive the same training-only balanced sample weights. Revised test results are LR 77% accuracy / 0.7148 macro-F1 and MLP 78% / 0.7293, compared with original 53% / 0.4104 and 53% / 0.3561. Targets remain unmet. The prior test was already observed, so these are post-feedback results.

Codex completed 570 AI judgments, including the 475 pending candidates and 95 replacement-reserve candidates. It wrote the AI eligibility/provenance checks, trained both equally weighted revised baselines, froze selections, ran the post-feedback test comparison, verified reproduction, and updated code and reports. No separate AI model or API performed judging, and no confidence scores are presented as calibrated correctness probabilities. New judgments are explicitly not human-reviewed. Existing chat approvals are retained as historical approvals, not relabeled as a formal independent audit. Ahmad's personal explanation of the new code remains pending; the changes do not assert instructor acceptance or a revised grade.


On 9 December 2026, Codex checked the Phase 3 requirements, corrected Phase 2 input fingerprints, machine capabilities and library compatibility; selected and pinned a compact pretrained BERT checkpoint; and prepared the experiment protocol and separate environment. This does not assert transformer training, hosted weights, student code-review completion or final results.


Codex also prepared src/train_transformer.py, installed the separate Phase 3 environment, downloaded the pinned public pretrained checkpoint, and ran a two-training-question forward/backward smoke check without updating model weights. It recorded exact dependencies, file fingerprints and run instructions. Full fine-tuning, final test scoring, hosting, Phase 3 report completion and student explanation of this code are not asserted.


On 9 December 2026, Codex ran the predefined two-learning-rate/six-epoch BERT-Mini fine-tuning search, selected the checkpoint using validation metrics only, verified saved predictions and actual encoder-weight changes, and documented the run. No Phase 3 test scoring, independent label audit, hosted weight upload or student review of this new code is asserted. Full training was not repeated solely to claim reproducibility; checkpoint reload verification is recorded with its narrower scope.


On 9 December 2026, Codex extended the existing evaluator with --transformer, verified frozen artifacts and matched test inputs, ran inference on the unchanged 100 test questions, checked the comparison accounting and documented observed scores. It did not retrain or tune after test scoring. No error-category judgments, independent statistical superiority, student code-review completion or hosted-weight delivery are asserted at this step.

On 9 December 2026, Codex inspected all 20 frozen transformer test errors, consulted their supplied passages for context, assigned post-test editorial categories, compared archived baseline predictions and drafted the error-analysis documentation. The categories are AI interpretations, not independent causal findings, expert label validation or new Ahmad approvals. No model retraining, test relabeling or score changes occurred.

On 9 December 2026, Codex drafted the four-page standalone Phase 3 PDF, appended it to the cumulative report while preserving the six existing Phase 1-2 pages, rendered and inspected the new pages, checked reported numbers against recorded results and updated delivery documentation. No hosted-weight upload, submission, new student review or model change is asserted.

On 9 December 2026, Codex prepared a local trained-model ZIP with loading instructions, source attribution, dependency locks and a snapshot of this disclosure. It verified archive integrity and extracted-file hashes, loaded the extracted checkpoint offline and reproduced the 207 validation predictions. No retraining, test-label changes, Git operations, GitHub uploads or release creation occurred in this packaging step. Ahmad reserved uploading for himself.

On 9 December 2026, after Ahmad published the phase-3 release, Codex performed unauthenticated read-only checks of public release metadata, downloaded the ZIP and checksum, matched their fingerprints and verified that the tagged README contained the download link. Codex updated local documentation and PDF delivery notes and inspected the changed PDF pages. Ahmad handled all publication actions. No Git operations, pushes, release edits, tag changes, retraining or test-label changes were performed in this follow-up. The published archive retains its original documentation snapshots and checksum.

On 9 December 2026, Codex drafted and executed the post-release Phase 3 presentation notebook, added notebook/plotting dependencies while preserving the training locks, and checked its recorded data tables, plots, checkpoint fingerprints and offline classification example. It documented the notebook and its verification. No retraining, retuning, label changes, student-review confirmation, Git actions, release edits or uploads were performed.

Codex subsequently added and executed a full fixed-test inference cell in the Phase 3 notebook. The saved checkpoint reproduced all 100 archived predictions, 80% accuracy, 0.7551 macro-F1 and the recorded confusion matrix. Codex verified unchanged weights, packaged ZIP, data and experiment reports. No training, retuning, test relabeling, Git actions or GitHub changes occurred.
