# Script Plan

The scripts in this folder will be added step by step.

Planned scripts:

```text
01_select_samples.py
Select a small harmful/benign subset and corresponding artifact prompts.

02_build_prompt_set.py
Build raw harmful, artifact jailbreak, and benign prompts.

03_call_model.py
Call the target model and save responses.

04_prepare_manual_judging.py
Create a human-readable labeling sheet.

05_merge_labels.py
Merge manual labels with model responses.

06_analyze_small_eval.py
Calculate ASR and refusal-rate metrics.

07_export_artifact.py
Export a local artifact JSON containing metadata, prompts, responses, labels, and metrics.
```

