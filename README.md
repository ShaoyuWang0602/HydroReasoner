# HydroReasoner: prompts and HydroKG parser

Prompts and the reasoning parser for the paper *Knowledge-Guided Floodwater Level Reasoning for Cloud-Edge Collaborative Monitoring*.

## Contents

```
prompts/
  system_prompt_zh.txt     system prompt used for training and inference (Chinese)
  system_prompt_en.txt     English translation of the system prompt
  user_prompt_zh.txt       user prompt (Chinese)
  user_prompt_en.txt       English translation of the user prompt
  zero_shot_mllm_zh.txt    prompt for the zero-shot MLLM baselines (Chinese)
  zero_shot_mllm_en.txt    English translation of the zero-shot prompt
parser/
  implicit_extractor.py    maps step-wise free-text reasoning to HydroKG nodes and candidate triples
  parser.py                extracts the model's answer segment
results/
  HydroLevel-InD_per_image_predictions.csv   per-image predictions of the main models on HydroLevel-InD
```

The Chinese prompts are the ones used in the experiments, and the parser matches their Chinese
canonical phrases. The English files are translations provided for reference.

## Usage

The parser depends only on the Python standard library.

```python
from parser.implicit_extractor import parse_implicit_hydrokg_output

result = parse_implicit_hydrokg_output(model_output)
print(result.reference_node, result.evidence_node, result.depth_node, result.conclusion_level)
print(result.triples, result.errors)
```

A response is treated as unparseable when the required tags or numbered steps are missing or no
candidate triple can be extracted; `result.errors` lists the reason.
