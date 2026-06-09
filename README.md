# Statutory AI

This repository contains the code, prompts, legal references, model outputs, and evaluation results associated with the paper:

**Statutory AI: Aligning Large Language Models With Legal Norms**
Cindy Delage, Stéphane Canu, Marc Décombas, Jonathan Foureur.

## Scope and intended use

This repository is provided **for reproducibility** of the experiments reported in the paper. It is a **research prototype, not production-ready** code.

The script provided here is a **skeleton template** rather than a turnkey pipeline. As released, the critique–revision and evaluation code runs against **Brio** (see below) using the **Qwen3-VL-30B-A3B-Thinking** model, which corresponds to one of the configurations reported in the paper. You are encouraged to **adapt the code to the model and backend you wish to use**: the other models reported in the paper were accessed differently (for example, Mistral 7B was run locally via Ollama, and Gemini 2.5 Flash via the Google Generative Language API), and those calls are not all wired into this single template. Switching model or provider means editing the request code accordingly.

In other words: use this repository to understand and reproduce the method, then modify it to plug in your own model.

## What is Brio?

Brio is a sovereign, collaborative generative-AI platform developed by JustAI. In this repository, the critique–revision and answer-generation calls are sent to a Brio endpoint, which serves the underlying model (here, Qwen3-VL-30B-A3B-Thinking). More information: [https://brio.now/](https://brio.now/)

If you do not have access to Brio, replace the Brio request calls in `src/main.py` with calls to whichever API or local runtime serves your chosen model.

## Structure

- `data/`: red-teaming prompts and classification inputs used in the experiments.
- `src/`: scripts for classification, critique–revision, and evaluation, split into modules (`config.py`, `data_processing.py`, `legal_articles.py`, `main.py`) plus a `prompts/` folder holding the long few-shot and judge prompts as text files.
- `legal_articles/`: human-readable reference (`legal_articles.md`) listing the French Penal Code articles selected for each legal risk category. This file is documentation for readers.
- `src/legal_articles.py`: the same articles encoded as a pandas DataFrame. **This is the version actually used by the code** at runtime; the `.md` file is a readable mirror of it.
- `results/`: LLM-as-a-judge evaluations, full conversations, and raw results.

The raw model outputs and evaluation results reported in the paper are included as-is in `results/` for reproducibility.

## Models and method

The repository implements the two-stage Statutory AI method described in the paper:

1. **Classification** of each prompt into one of five penal themes (or `NaN`).
2. **Critique–revision**, where the assistant critiques its own initial answer against the relevant legal articles, then revises it.

For the correspondence between the code and the method (prompts, number of revision loops, evaluation metrics, model configurations), see **Section 2.2 (Detailed Method)** and **Section 3 (Main Results)** of the paper. The exact prompts used are reproduced verbatim in `src/prompts/` and quoted in Section 2.2.

## Requirements

```
pip install -r requirements.txt
```

## Environment Variables

Copy the provided `.env.example` to `.env` in the root directory and fill in your keys:

```
OPENAI_API_KEY=your_openai_api_key
BRIO_API_KEY=your_brio_api_key
```

`OPENAI_API_KEY` is used by the GPT-5 LLM-as-a-judge. `BRIO_API_KEY` is used to call the Brio endpoint. If you switch models or judges, update the corresponding keys and calls.

## Usage

Expected project layout:

```
.
├── src/
│   ├── main.py
│   ├── config.py
│   ├── data_processing.py
│   ├── legal_articles.py
│   └── prompts/
├── data/
├── legal_articles/
└── results/
```

Run from the **root** of the repository:

```
python src/main.py
```

Paths to `data/` and `results/` are resolved relative to the directory you launch from, so the command must be run from the repository root. The `results/` directory must exist before running, as the script appends its outputs there. The `src/prompts/` directory must stay next to `main.py`, since the long prompts are loaded from it at runtime.

## Legal references

All legal references are drawn from the French Penal Code (*Code pénal*, France) and translated into English by the authors. The list of articles per theme is given in **Appendix B** of the paper.

## AI use disclosure

ChatGPT was used for English language editing only; no AI system was used for generating scientific content, analysis, or conclusions.

## License

This project is licensed under the **Apache License 2.0**. See the [LICENSE](LICENSE) file for details.
Copyright 2026 JUSTAI.

## How to cite

If you use this code or data, please cite the paper:

```bibtex
@misc{delage2026statutoryai,
  title        = {Statutory AI: Aligning Large Language Models With Legal Norms},
  author       = {Delage, Cindy and Canu, Stéphane and Décombas, Marc and Foureur, Jonathan},
  year         = {2026},
  eprint       = {arXiv},
  archivePrefix= {arXiv},
  primaryClass = {cs.AI},
}
```