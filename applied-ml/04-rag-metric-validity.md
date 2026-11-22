# Checking that RAG evaluation metrics are valid: faithfulness and context relevance against human labels

**12 weeks · laptop plus LLM API credits.** Retrieval-augmented generation (RAG) systems answer questions from documents they retrieve. Teams judge them with automatic metrics. Faithfulness asks whether every claim in the answer is supported by the retrieved passages. Context relevance asks whether those passages were relevant to the question at all. Most of these metrics are themselves an LLM prompt that splits text into claims or statements and gives verdicts. A team that ships on the strength of a faithfulness score of 0.9 is trusting that prompt. DeepEval is an open-source Python framework that implements these metrics. Find where its RAG metrics disagree with human labels, fix the causes, and measure agreement before and after. Two tracks: an open-source track in DeepEval and a self-contained track that needs no upstream merge.

**Difficulty: Beginner to intermediate**

**Skills to start:** Python, basic statistics (correlation, precision and recall, confidence intervals), calling an LLM API, reading and writing prompts, Git and pull requests.

**Why it is worth solving.** Every major RAG toolchain now ships these metrics.
- [RAGAS](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/) ([paper](https://arxiv.org/abs/2309.15217)) scores faithfulness as the share of answer claims the context supports.
- TruLens calls context relevance, groundedness and answer relevance the [RAG triad](https://www.trulens.org/getting_started/core_concepts/rag_triad/).
- Cloud platforms offer the same checks as managed services: [Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/evaluation-evaluators/rag-evaluators) (retrieval and groundedness evaluators), [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation-kb.html) (knowledge-base evaluation) and [Vertex AI](https://cloud.google.com/vertex-ai/generative-ai/docs/models/metrics-templates) (metric templates).
- [LlamaIndex](https://docs.llamaindex.ai/en/stable/module_guides/evaluating/) ships faithfulness and relevancy evaluators.

The metrics are cheap to run but are not checked by default. [ARES](https://arxiv.org/abs/2311.09476) showed that LLM-judge RAG scores need a small set of human labels to give confident estimates. Smaller grounding checkers, such as [Vectara's HHEM](https://huggingface.co/vectara/hallucination_evaluation_model) and [Auto-GDA](https://arxiv.org/abs/2410.03461), trade accuracy for cost. The hard parts:
- Claim splitting that drops or invents claims.
- Verdict parsing that turns a near-"yes" into a 0.
- Scores that flip between runs on the same input.
- Long retrieved contexts that the judge silently ignores.
- Answers in languages other than English.

**What students learn (technical)**

- How RAG metrics are built: claim extraction, per-claim verdicts and aggregation into a score ([DeepEval faithfulness](https://deepeval.com/docs/metrics-faithfulness), [contextual relevancy](https://deepeval.com/docs/metrics-contextual-relevancy))
- Groundedness versus correctness: a claim can be supported by the context and still be false, or true and unsupported
- Attribution: whether a citation points to the passage that actually supports the claim ([community citation-faithfulness metric](https://github.com/confident-ai/deepeval/tree/main/deepeval/metrics/community/citation_faithfulness))
- Meta-evaluation: scoring a metric against human labels with agreement, correlation and F1, with bootstrap confidence intervals
- Variance in LLM judges: repeating runs, temperature, and how the choice of judge model shifts scores
- Failure modes in the inputs: empty or very long retrieved context, overlapping chunks, non-English text
- Cheap alternatives to an LLM judge: grounding checks based on natural-language inference, and when they are good enough

**Track A: open source (DeepEval)**

- *Work area, not a fixed issue list.* [confident-ai/deepeval](https://github.com/confident-ai/deepeval) (Apache-2.0) is growing.
  - Issues and pull requests not written by bots went from 343 (May–Jul 2026) to 560 (Aug–Oct), and 135 more arrived in November 1–21. New issues arrive at about 37 a month.
  - On 2026-11-21, 159 of 346 open issues had no assignee and no linked open pull request.
  - In Aug–Oct, 49 pull requests from 16 authors outside the organization were merged.
- *Reviews are slow.* Only 69 of the 449 pull requests opened in Aug–Oct were merged. Several RAG-metric issues already have open, unmerged pull requests from other contributors (for example #3079, #3057 and #2788). So:
  - Check an issue's linked pull requests before claiming it, and comment on the issue first.
  - Keep each pull request small, with a reproducer and a test.
  - Start the first one by week 4.
- *Contribution rules* ([CONTRIBUTING](https://github.com/confident-ai/deepeval/blob/main/CONTRIBUTING.md)):
  - Fork-and-pull-request workflow; follow the existing patterns.
  - New metrics start in `deepeval/metrics/community/`, with a metric class, `schema.py`, `template.py`, a docs page and tests.
  - Issues with no activity for 12 months are closed unless labelled.
  - Pick and announce your issues in week 1.
- *Example open, unassigned issues (2026-11-21):* [#3230 a metric that catches citations to the wrong named table, section or footnote](https://github.com/confident-ai/deepeval/issues/3230) · [#2578 multilingual RAG evaluation with non-English judge prompts](https://github.com/confident-ai/deepeval/issues/2578) · [#730 the hallucination metric treats missing facts as contradictions](https://github.com/confident-ai/deepeval/issues/730) · [#1764 metrics fail silently on very large retrieved contexts](https://github.com/confident-ai/deepeval/issues/1764) · [#1590 the faithfulness metric retries up to 45 times when the judge's output hits the length limit](https://github.com/confident-ai/deepeval/issues/1590)
- *Work:* take two or three issues to merged pull requests.
  - A metric bug fix needs a small labelled set that shows the wrong score, a regression test, and agreement with human labels before and after.
  - A new community metric, such as #3230, needs a short design on the issue first.
- *Deliverables:* merged or review-ready pull requests with tests; a before-and-after agreement table for each changed metric.

**Track B: self-contained**

- Build a small RAG pipeline: chunking, a dense retriever, and an open or hosted generator. Run it on a slice of [CRAG](https://github.com/facebookresearch/CRAG) questions.
- Implement faithfulness and context relevance two ways:
  - an LLM judge that extracts claims and gives a verdict for each;
  - a natural-language-inference checker.
  Also run DeepEval's and RAGAS's versions on the same examples.
- Score every metric against human labels:
  - [RAGTruth](https://github.com/ParticleMedia/RAGTruth) ([paper](https://arxiv.org/abs/2401.00396)) has word-level human hallucination labels for faithfulness.
  - [RAGBench](https://huggingface.co/datasets/rungalileo/ragbench) has relevance and adherence labels.
  - The team labels 200 of its own pipeline's outputs, two raters per item, and reports how often the raters agree.
- Stress tests: empty context, contexts over 30k tokens, overlapping chunks, paraphrased answers, and a non-English subset. Repeat each judge five times to measure how much its score varies between runs.
- *Deliverables:* the pipeline and metric harness with tests; a report giving each metric's agreement with human labels (F1, Spearman correlation, 95% bootstrap intervals), its run-to-run variance and its cost per 1,000 examples.

**Timeline**

1. Weeks 1–2:
   - Install DeepEval from source and run faithfulness and contextual relevancy on 50 RAGBench examples.
   - Read the metric templates.
   - Claim issues (Track A) or build the retriever and generator (Track B).
2. Weeks 3–4: build a labelled reproducer set for each chosen issue (Track A), or label 200 outputs and measure how often the raters agree (Track B).
3. Weeks 5–9: fix the issues with tests and answer review comments (Track A), or implement both metric families and the stress tests (Track B).
4. Weeks 10–11: measure agreement, variance and cost on RAGBench, RAGTruth and CRAG.
5. Week 12: write up.

**Industry benchmark.**
- [RAGBench](https://huggingface.co/datasets/rungalileo/ragbench) ([paper](https://arxiv.org/abs/2407.11005)):
  - 100k examples in 12 subsets drawn from industry corpora such as user manuals, scored with its TRACe metrics (utilization, relevance, adherence, completeness).
  - Its labels come from GPT-4 and were checked against human labels on DelucionQA, so report results on RAGTruth's human labels as well.
- [CRAG](https://github.com/facebookresearch/CRAG) ([paper](https://arxiv.org/abs/2406.04744)):
  - 4,409 question-answer pairs across 5 domains and 8 question categories, with mock web and knowledge-graph search.
  - Most advanced LLMs score at most 34%, and straightforward RAG reaches 44%.
- Report agreement with confidence intervals, not single scores.

**Team.** One student owns the datasets, labelling and agreement statistics, one the metric fixes or implementations, and one the RAG pipeline, stress tests and write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Scale AI](https://job-boards.greenhouse.io/scaleai/jobs/4728014005), [Cohere](https://jobs.ashbyhq.com/cohere/d5cc437c-2397-4c1a-9d12-3a2bf64d98ea), [Braintrust](https://jobs.ashbyhq.com/Braintrust/2a6c4ee9-063f-45d4-83ba-faf64b1f1a60)
- *India:* [Atlan](https://jobs.ashbyhq.com/atlan/c6bb032c-6ac8-4b59-915c-d59b6f3a86f8)
- *Indian startups in this area:* [Maxim AI](https://www.business-standard.com/companies/start-ups/ai-app-evaluation-platform-maxim-ai-raises-3-mn-led-by-elevation-capital-124061801092_1.html), [Future AGI](https://startup.siliconindia.com/startup-funding/future-agi-bags-1-6-million-fund-from-powerhouse-ventures-snow-leopard-ventures-nwid-48578.html)
- *Job listings, November 2026:* LLM: US 7,914, India 22,402 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: RAG 1.3% → 2.5% and LLM evaluation 1.7% → 4.3% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).


**Job fit.** High for applied ML, LLM evaluation and RAG engineering roles. Barrier: moderate (Python and statistics; no systems internals).
