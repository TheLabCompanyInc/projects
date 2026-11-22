# Applied machine learning projects: student guide

As of 2026-11-21

Six project specifications for teams of three students, each 12 weeks. Each project works in a growing open-source area of applied machine learning for language models: document parsing, retrieval models, evaluation harnesses, RAG metrics, adapter fine-tuning and prompt optimization. Each has two tracks: an open-source track that lands fixes upstream, and a self-contained track that needs no upstream merge. Each is measured against an industry benchmark. Hardware ranges from a laptop with LLM API credits to one 48 GB GPU.

## The problem worth solving

Teams that build on language models spend most of their effort around the model: getting documents into clean text, retrieving the right passages, measuring quality honestly and adapting the model cheaply. Errors at each stage carry into the final answer, and many published scores depend on details of grading.

- **Retrieval starts with parsing and the right retriever.** Parse errors carry through to retrieval and generation, and dense, sparse, late-interaction and reranking models each fit different corpora and budgets (projects 1, 2).
- **Scores are only as good as the scorer.** Answer extraction, instruction checkers and LLM-judged RAG metrics can mark correct answers wrong, so they need checking against human labels and reproducible runs (projects 3, 4).
- **Adapting a model is now a product.** LoRA variants and prompt optimizers each claim gains that must be checked under the same harness and budget (projects 5, 6).
- **Why open source.** Merged pull requests are public proof of skill, reviewed by the projects' own maintainers.

## Projects

1. [Parsing documents for RAG: layout, tables and OCR with Docling](01-document-parsing-rag.md) · Intermediate · laptop (a GPU helps for VLM pipelines) · Track A: Docling · OmniDocBench, olmOCR-Bench
2. [Retrieval models: dense, sparse, late-interaction and reranking with Sentence Transformers](02-retrieval-models.md) · Intermediate · laptop and one GPU · Track A: Sentence Transformers, with MTEB · BEIR, MTEB
3. [Fixing scorer errors in LLM evaluation harnesses: answer extraction, instruction checkers and reproducible scores](03-eval-harness-scorers.md) · Beginner to intermediate · laptop plus one 16–24 GB GPU or an inference API · Track A: Inspect (lm-evaluation-harness as alternate) · MMLU-Pro, IFEval, GSM8K
4. [Checking that RAG evaluation metrics are valid: faithfulness and context relevance against human labels](04-rag-metric-validity.md) · Beginner to intermediate · laptop plus LLM API credits · Track A: DeepEval · RAGBench, CRAG, RAGTruth human labels
5. [Parameter-efficient fine-tuning: correctness of LoRA variants with PEFT](05-peft-lora-variants.md) · Intermediate to advanced · one 48 GB GPU · Track A: PEFT · GSM8K, IFEval, MMLU-Pro
6. [Optimizing LLM programs: prompt and few-shot optimizers with DSPy](06-dspy-prompt-optimization.md) · Intermediate · laptop plus LLM API credits · Track A: DSPy · HotpotQA, FRAMES

Each project file lists what students learn, both tracks, a timeline, the benchmark, companies hiring in the US and India, and job-listing counts.

## Hardware

- **Laptop plus LLM API credits (4, 6):** no local GPU needed.
- **Laptop, GPU optional or small (1, 2):** a GPU helps for Docling's VLM pipelines; a free Colab or Kaggle GPU is enough for small retrieval models.
- **One 16–24 GB GPU or an inference API (3).**
- **One 48 GB GPU (5):** an L40S, RTX 6000 Ada or A6000, or a 24 GB GPU with a 1–2B model.

## Getting started

1. **Pick issues in week 1.** Example issues in each project were open and unassigned on 2026-11-21. They are examples; choose current ones with the maintainers.
2. **Check each project's contribution rules.** Some projects require DCO sign-off or a Contributor License Agreement, and some require AI assistance to be disclosed or limit AI-generated pull requests.
3. **Talk to maintainers first.** Comment on the issue before writing code, so a maintainer expects the pull request.

## How hiring managers will judge the work

- **Bring:** merged pull requests with your names, benchmark scores with the exact command and seed to reproduce them, and a short write-up of what did not work.
- **Prepare to explain:** why your score changed, how you know the scorer is right, and how much of the gain survives a different model or dataset.
