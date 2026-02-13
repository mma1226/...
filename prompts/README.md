# VBench Prompt Suites

This directory contains the evaluation prompt suites used by VBench.

## Structure

- `prompts_per_dimension/` - Dimension-specific prompt lists in JSON format

Each prompt file contains a list of text prompts designed to evaluate
specific aspects of video generation quality.

## Format

```json
[
    {
        "prompt_en": "A cat walking on grass",
        "dimension": "subject_consistency"
    }
]
```
