# Statutory AI

This repository contains the code, prompts, legal references, model outputs, and evaluation results associated with the paper:

**Statutory AI: Aligning Large Language Models With Legal Norms**

## Structure

- `data/`: red-teaming prompts used in the experiments.
- `src/`: scripts used for classification, critique-revision, and evaluation.
- `legal_articles/`: French Penal Code articles selected for each legal risk category.
- `results/`: LLM-as-a-judge evaluations, full conversations and raw results.

## Environment Variables

Create a .env file in the root directory:
OPENAI_API_KEY=your_openai_api_key
BRIO_API_KEY=your_brio_api_key

## Legal references

All legal references are drawn from the French Penal Code (*Code pénal*, France) and translated into English by the authors.

## AI use disclosure

ChatGPT was used for English language editing only; no AI system was used for generating scientific content, analysis, or conclusions.

## Reproducibility

The provided scripts and data are intended to reproduce the experiments reported in the paper.  
They reflect a research prototype and are not production-ready.