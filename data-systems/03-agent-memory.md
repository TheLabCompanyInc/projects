# Agent memory: time-aware knowledge graphs and hybrid retrieval with Cognee

**12 weeks · laptop and LLM API credits.** An AI agent forgets a conversation once it falls out of the model's context window. A memory layer fixes this. It extracts facts, people and events from past conversations and documents, stores them in a knowledge graph and a vector index, and retrieves the right ones for the next question. Facts also change, so the layer has to know when each one was true: "where does she work now?" and "where did she work in March?" need different answers. Cognee is an open-source memory layer that builds a timestamped knowledge graph over graph, vector and relational stores. Fix correctness and scale bugs in its ingestion and retrieval, and measure memory accuracy, token cost and latency on standard long-term memory benchmarks. Two tracks: an open-source track in Cognee and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python (including async code), SQL basics, basic graph concepts (nodes, edges, traversal), calling an LLM API.

**Why it is worth solving.** Long-term memory is now a standard part of agent platforms. AWS ([Bedrock AgentCore Memory](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory.html)), Google ([Memory Bank](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/memory-bank/overview)) and Microsoft ([Foundry Agent Service memory](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/concepts/agent-memory)) offer managed memory services. [LangGraph](https://docs.langchain.com/oss/python/langgraph/memory) keeps long-term memory "across sessions", and Anthropic's [memory tool](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/memory-tool) lets a model store and retrieve information across conversations. Open-source memory layers take different designs: temporal knowledge graphs ([Graphiti](https://github.com/getzep/graphiti), [paper](https://arxiv.org/abs/2501.13956)), extracted facts with optional graph memory ([Mem0](https://github.com/mem0ai/mem0), [paper](https://arxiv.org/abs/2504.19413)), agent-managed memory tiers ([Letta](https://github.com/letta-ai/letta), [MemGPT paper](https://arxiv.org/abs/2310.08560)), and graph plus vector pipelines ([Cognee](https://github.com/topoteretes/cognee)). The hard parts are the same in all of them. Facts change, so knowledge updates and temporal reasoning are scored as separate abilities in [LongMemEval](https://github.com/xiaowu0162/LongMemEval). Graph, vector and relational stores must stay consistent when memory is updated or deleted. And extracting facts with an LLM at ingest costs tokens on every write.

**What students learn (technical)**

- How text becomes memory: LLM-based extraction of entities, relations and events, entity resolution and de-duplication, and storing the result in graph and vector stores ([remember](https://docs.cognee.ai/core-concepts/main-operations/remember))
- Time in memory: event timestamps, validity windows for facts, and answering questions about a time range ([Cognee temporal retriever](https://github.com/topoteretes/cognee/blob/main/cognee/modules/retrieval/temporal_hybrid_retriever.py), [Graphiti](https://github.com/getzep/graphiti))
- Hybrid retrieval: approximate nearest-neighbour search ([pgvector HNSW](https://github.com/pgvector/pgvector#hnsw)), keyword search, graph neighbourhood expansion, and rank fusion ([reciprocal rank fusion](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf), [hybrid search in Postgres](https://github.com/pgvector/pgvector#hybrid-search)) ([recall](https://docs.cognee.ai/core-concepts/main-operations/recall))
- Storage design: separate graph, vector and relational stores against one Postgres instance, and keeping them consistent on update and delete ([forget](https://docs.cognee.ai/core-concepts/main-operations/forget))
- Pipeline correctness: deletes that race with ingestion, idempotent re-ingestion of the same file, timeouts and cancellation of long LLM calls
- Evaluating memory: LLM-as-judge accuracy by question category, plus ingestion tokens, query latency percentiles and storage size

**Track A: open source (Cognee)**

- *Work area, not a fixed issue list.* Cognee is growing. Issues and pull requests not written by bots went from 1,516 (May–Jul 2026) to 2,100 (Aug–Oct), and issues alone from 390 to 868. Much of the rise is a hackathon of data-connector requests; without those, the totals are 1,244 and 1,388. In Aug–Oct, 82 pull requests from 51 authors outside the core team were merged, out of 363 opened. On 2026-11-21, 751 issues were open and 357 had no assignee and no linked open pull request. Of those 357, 303 are connector requests and 17 are automated telemetry reports, leaving 37 in the core library. New issues outside connector requests ran at 64 in August, 32 in September and 104 in October. The issues below are examples only. Issues draw several volunteers quickly, so pick fresh ones and announce yours in week 1.
- *How to contribute.* Open pull requests against the `dev` branch with signed-off commits and screenshots of passing tests ([CONTRIBUTING](https://github.com/topoteretes/cognee/blob/main/CONTRIBUTING.md)). Write the description yourself: the [pull request template](https://github.com/topoteretes/cognee/blob/main/.github/pull_request_template.md) asks for no AI-generated descriptions. For larger changes, propose a design on the issue first.
- *Example open, unassigned issues (2026-11-21):* [#4069 reuse existing extractions when the same file is added to another dataset](https://github.com/topoteretes/cognee/issues/4069) · [#5778 search has no timeout or cancellation](https://github.com/topoteretes/cognee/issues/5778) · [#6076 graph-completion retriever drops global context on the batch path](https://github.com/topoteretes/cognee/issues/6076) · [#6170 embedded graph store crashes at about 1,650 documents during ingestion](https://github.com/topoteretes/cognee/issues/6170) · [#3805 truth-weighted reranking is not applied to entity and fact results](https://github.com/topoteretes/cognee/issues/3805)
- *Work:* reproduce two or three issues with tests, fix them, and measure before and after with Cognee's [evaluation harness](https://github.com/topoteretes/cognee/blob/main/cognee/eval_framework/README.md), which already has a [LoCoMo adapter](https://github.com/topoteretes/cognee/blob/main/cognee/eval_framework/benchmark_adapters/locomo_adapter.py). The harness has no LongMemEval adapter yet; adding one is a good proposal to raise on an issue.
- *Deliverables:* merged fixes with tests; before-and-after accuracy, token and latency measurements.

**Track B: self-contained**

- Build a benchmark harness in Python that runs four memory designs with one fixed LLM and one fixed embedding model: the whole conversation in context, plain chunk retrieval in Postgres with [pgvector](https://github.com/pgvector/pgvector) (HNSW index, optional keyword fusion), [Mem0](https://github.com/mem0ai/mem0), and [Graphiti](https://github.com/getzep/graphiti). Add Cognee if time allows.
- Run [LongMemEval](https://github.com/xiaowu0162/LongMemEval) (the _S set) and [LoCoMo](https://github.com/snap-research/locomo). Report accuracy for each question category, especially temporal reasoning and knowledge updates. Also report ingestion tokens, query p50 and p95 latency, and storage size.
- Add a change-over-time test: feed facts that are later corrected or deleted, then check whether each design still returns the stale fact after an update or a delete.
- *Deliverables:* the harness with tests; a report comparing accuracy by category, cost, latency and stale-fact rate across the four designs.

**Timeline**

1. Weeks 1–2: run Cognee locally ([README](https://github.com/topoteretes/cognee)); store, query and delete memory; run the LoCoMo harness on a small sample; land one small fix.
2. Weeks 3–5: reproduce chosen issues (Track A) or build the full-context and pgvector baselines with LongMemEval scoring (Track B).
3. Weeks 6–9: fix issues with tests (Track A) or add Mem0 and Graphiti and the change-over-time test (Track B).
4. Weeks 10–11: measure on the full benchmarks with the same LLM, embedder and retrieval budget.
5. Week 12: write up.

**Industry benchmark.** [LongMemEval](https://github.com/xiaowu0162/LongMemEval) ([ICLR 2025](https://arxiv.org/abs/2410.10813)): 500 questions on five abilities (information extraction, multi-session reasoning, knowledge updates, temporal reasoning, abstention). In the _S set each chat history is about 115k tokens, roughly 40 sessions ([data](https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned)). Answers are scored with its [evaluation script](https://github.com/xiaowu0162/LongMemEval/tree/main/src/evaluation). [LoCoMo](https://github.com/snap-research/locomo) ([paper](https://arxiv.org/abs/2402.17753)): very long conversations averaging 300 turns and 9K tokens over up to 35 sessions, annotated for question answering and event summarization. Report accuracy for each category together with ingestion tokens and p50 and p95 query latency, with the LLM and embedder held fixed across systems.

**Team.** One student owns the stores and setup (Postgres with pgvector, the graph store), one the fixes or the harness adapters, and one evaluation and measurement. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Pinecone](https://jobs.ashbyhq.com/pinecone/7ef089cb-a721-4ad8-a6d0-c390e64991d2), [Zilliz](https://jobs.ashbyhq.com/zilliz/a1668ee9-b8ed-473f-9337-65d775a83da3), [SingleStore](https://job-boards.greenhouse.io/singlestore/jobs/8205427)
- *India:* [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8829029002), [MongoDB](https://www.mongodb.com/careers/job/?gh_jid=8208074)
- *Indian startups in this area:* [Composio](https://jobs.ashbyhq.com/composio/a4046674-59ee-41fd-9045-2a7058a467e1)
- *Job listings, November 2026:* PostgreSQL: US 3,726, India 22,778 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: AI agents 10.6% → 20.3% and search and retrieval 1.4% → 2.0% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** Memory systems publish scores under their own setups. Mem0's README, for example, says its LoCoMo and LongMemEval numbers reflect its managed platform, not the open-source SDK. A controlled comparison of temporal-graph, graph and plain vector memory, with one fixed LLM and embedder, broken down by temporal and knowledge-update questions and costed in tokens and latency, is an open and measurable question.

**Job fit.** High for AI-infrastructure, search and retrieval, and database roles on agent platforms. Barrier: medium (several stores to run, LLM API costs).
