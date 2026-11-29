# HydroReasoner: prompts and HydroKG parser

Prompts and the reasoning parser for the paper *Knowledge-Guided Floodwater Level Reasoning for Cloud-Edge Collaborative Monitoring*.

> **Status: preliminary snapshot.** This is an earlier version of the prompt and parser
> (`<content>` output tags, earlier HydroKG node vocabulary). The version described in the paper
> will replace it in a later update.

## Contents

```
prompts/
  system_prompt_zh.txt     system prompt used for training and inference (Chinese)
  user_prompt_zh.txt       user prompt
parser/
  implicit_extractor.py    maps step-wise free-text reasoning to HydroKG nodes and candidate triples
  parser.py                extracts the model's answer segment
```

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
