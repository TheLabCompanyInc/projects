# Parsing documents for RAG: layout, tables and OCR with Docling

**12 weeks · laptop plus LLM API credits (a GPU helps for vision-language parsers).** Retrieval-augmented generation (RAG) answers questions from a company's own documents, and most of those documents are PDFs, scans and slide decks. Before anything can be retrieved, a parser has to turn each page into clean text and structure. It has to find the reading order across columns, rebuild tables cell by cell, recognize text in scanned images, and drop headers and footers. When a parser merges two table columns or reads a two-column page straight across, the retriever indexes wrong text and the model answers wrongly with confidence. Docling is an open-source document converter that combines layout detection, table-structure recognition and OCR, and exports Markdown, JSON and chunks ready for RAG. Work on its layout, table and format-backend code, and measure parse quality and how it changes downstream answers. Two tracks: an open-source track in Docling and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, basic machine learning (classification, bounding boxes, evaluation metrics), comfort reading model and pipeline code, basic knowledge of how RAG works (chunking, embeddings, retrieval).

**Why it is worth solving.** Document parsing is a standard first stage of RAG across the industry. Cloud providers ship layout models that return paragraphs, tables, headings and reading order: [Azure Document Intelligence](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/prebuilt/layout), [Google Document AI's layout parser](https://cloud.google.com/document-ai/docs/layout-parse-chunk), which also chunks for RAG, and [Amazon Textract layout](https://docs.aws.amazon.com/textract/latest/dg/layoutresponse.html). Data platforms build it in, for example Databricks [`ai_parse_document`](https://docs.databricks.com/aws/en/sql/language-manual/functions/ai_parse_document). Model vendors and RAG frameworks sell it as a product: [Mistral OCR](https://docs.mistral.ai/capabilities/document_ai/basic_ocr/) and [LlamaParse](https://docs.cloud.llamaindex.ai/llamaparse/overview). Open-source options include [Unstructured](https://docs.unstructured.io/open-source/core-functionality/partitioning), [Marker](https://github.com/datalab-to/marker) and [MinerU](https://github.com/opendatalab/MinerU). Parse errors do not stay local. [OHR-Bench](https://arxiv.org/abs/2412.02592) shows that OCR and formatting errors carry through to both retrieval and generation, and that no parser it tested was good enough to avoid this. The hard parts are reading order on complex layouts, tables with merged and spanning cells, formulas, scanned pages, and deciding which errors actually hurt answers.

**What students learn (technical)**

- Document layout analysis as object detection: page regions, classes and confidence, trained on [DocLayNet](https://github.com/ds4sd/DocLayNet) ([paper](https://arxiv.org/abs/2206.01062))
- Table-structure recognition: predicting rows, columns and spanning cells ([TableFormer](https://arxiv.org/abs/2203.01017)) and scoring them with tree-edit-distance similarity, TEDS ([PubTabNet](https://arxiv.org/abs/1911.10683))
- Reading order and post-processing: merging detected regions with the PDF's text cells, and why heuristics here reorder or drop text ([Docling technical report](https://arxiv.org/abs/2408.09869))
- Programmatic PDF text extraction against OCR, and when each is used ([docling-parse](https://github.com/docling-project/docling-parse))
- End-to-end vision-language parsers, which read a page image and write structured text in one model, against modular pipelines ([granite-docling](https://huggingface.co/ibm-granite/granite-docling-258M), a 258M-parameter model that runs inside Docling; optionally [olmOCR](https://arxiv.org/abs/2502.18443), a 7B model that needs a GPU)
- A unified document model and structure-aware chunking for retrieval ([DoclingDocument](https://docling-project.github.io/docling/concepts/docling_document/); [chunking](https://docling-project.github.io/docling/concepts/chunking/))
- Evaluating parsers: edit distance, TEDS, formula matching and unit-test style checks, and how these relate to retrieval recall and answer accuracy

**Track A: open source (Docling)**

- *Work area, not a fixed issue list.* Docling is growing fast. Issues and pull requests not written by bots went from 508 (May–Jul 2026) to 1,150 (Aug–Oct), with 386 more in November 1–21 alone. About 124 new issues arrive each month. On 2026-11-21, 450 of 773 open issues had no assignee and no linked open pull request.
- *Who reviews.* Maintainers merge outside work: 146 authors outside the maintainer organization had 330 pull requests merged in Aug–Oct, out of 503 merged in total.
- *Contribution rules.* Raise or comment on an issue before sending a fix or feature, and sign off every commit under the DCO, a one-line statement that you have the right to submit the code ([community CONTRIBUTING](https://github.com/docling-project/community/blob/main/CONTRIBUTING.md)). A change that improves conversion output must regenerate the reference test data, and those pull requests need two reviewers ([CONTRIBUTING](https://github.com/docling-project/docling/blob/main/CONTRIBUTING.md)). The issues below are examples: pick and claim yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#5410 a list item's last line is assigned to an enclosing text cluster, reordering the item](https://github.com/docling-project/docling/issues/5410) · [#5407 formula boxes are replaced by the union of their text cells, cutting off glyphs](https://github.com/docling-project/docling/issues/5407) · [#5294 expose character normalization so dashes and minus signs survive](https://github.com/docling-project/docling/issues/5294) · [#5447 AsciiDoc list continuation splits the list](https://github.com/docling-project/docling/issues/5447) · [#5510 DOCX header and footer hyperlinks resolve to the wrong target](https://github.com/docling-project/docling/issues/5510)
- *Work:* take two or three issues to merged pull requests. Each fix needs a small input document that reproduces the bug and a test that fails before the fix. For layout or formula issues such as #5410 and #5407, also report before-and-after scores from [docling-eval](https://github.com/docling-project/docling-eval) on the relevant OmniDocBench or DocLayNet pages.
- *Deliverables:* merged fixes with tests and regenerated reference data; before-and-after parse-quality measurements.

**Track B: self-contained**

- Build a PDF-to-Markdown pipeline with three interchangeable parsers: plain text extraction, Docling's modular pipeline (layout, TableFormer, OCR) and granite-docling through Docling's VLM pipeline. Score each on a 300-page subset of [OmniDocBench](https://github.com/opendatalab/OmniDocBench), 30 pages from each of its 10 document types.
- Build one RAG system with fixed chunking, embedding model, retriever and generator. Take 500 [OHR-Bench](https://github.com/opendatalab/OHR-Bench) questions, about 100 from each of its five evidence types (plain text, table, formula, chart, reading order), and parse the pages they come from with each parser. Measure retrieval recall and answer accuracy for each parser.
- Core study, which errors matter: start from OHR-Bench's human-checked ground-truth text for those pages and damage one element type at a time: shuffle the reading order, flatten tables, drop formulas, inject OCR noise. Run the same 500 questions on each damaged copy, measure how much each one lowers answer accuracy, and compare structure-aware chunking with fixed-size chunking.
- *Deliverables:* the pipeline with tests; a report linking parse metrics (edit distance, TEDS) to retrieval recall and answer accuracy, broken down by element type and document type.
- *Stretch goals:* score the parsers on a second benchmark, [olmOCR-Bench](https://github.com/allenai/olmocr/tree/main/olmocr/bench), and add olmOCR as a fourth parser if the team has a GPU.

**Timeline**

1. Weeks 1–2: install Docling from source with `uv sync` ([docs](https://docling-project.github.io/docling/)). Convert a set of hard PDFs, inspect the DoclingDocument output, and run docling-eval on a sample of OmniDocBench. Claim issues (Track A) or download the OmniDocBench subset and the OHR-Bench pages and questions (Track B).
2. Weeks 3–5: reproduce the chosen issues and agree on a fix on each issue (Track A), or build the three-parser pipeline and score it (Track B).
3. Weeks 6–9: fix the issues with tests and reference data (Track A), or build the RAG system, run the 500 questions per parser and run the corruption study (Track B).
4. Weeks 10–11: measure parse quality, and for Track B answer quality, across document types.
5. Week 12: write up.

**Industry benchmark.** [OmniDocBench](https://github.com/opendatalab/OmniDocBench) ([paper](https://arxiv.org/abs/2412.07626)): 1,651 PDF pages across 10 document types, scored by text edit distance, table TEDS, formula CDM and reading order. Its leaderboard covers commercial and open-source parsers. [olmOCR-Bench](https://github.com/allenai/olmocr/tree/main/olmocr/bench) ([dataset](https://huggingface.co/datasets/allenai/olmOCR-bench)): over 7,000 machine-checkable unit tests across about 1,400 documents, split by category (tables, old scans, multi-column, headers and footers, math). For downstream impact, [OHR-Bench](https://github.com/opendatalab/OHR-Bench) has 8,500+ pages and 8,498 questions that tie parse errors to retrieval and answer quality. Report scores per category, not only the overall number.

**Team.** One student owns the environment, datasets and benchmark runs, one the fixes or the parser pipeline, and one evaluation (parse metrics and RAG answers) and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Reducto](https://jobs.ashbyhq.com/reducto/66e1299c-aaa9-4bee-b326-26afbd8b86ea), [LlamaIndex](https://jobs.ashbyhq.com/llamaindex/5ef32675-090d-4eb2-bca0-ddb6fbde0215), [Cohere](https://jobs.ashbyhq.com/cohere/d5cc437c-2397-4c1a-9d12-3a2bf64d98ea)
- *India:* [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8924868002), [Atlan](https://jobs.ashbyhq.com/atlan/c6bb032c-6ac8-4b59-915c-d59b6f3a86f8)
- *Indian startups in this area:* [Sarvam](https://www.sarvam.ai/products/akshar), [Docsumo](https://www.indianstartuptimes.com/startup-deep-dive/docsumo-deep-dive/)
- *Job listings, November 2026:* LLM: US 7,914, India 22,402 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: RAG 1.3% → 2.5% and LLMs 11.3% → 13.0% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for RAG, document-AI and applied-ML engineering roles. Barrier: medium (Python and careful evaluation; no systems programming).
