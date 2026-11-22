# Full-text and hybrid search in an embedded vector database: Lance and LanceDB

**12 weeks · laptop.** Retrieval for AI agents and RAG needs two kinds of search over the same data. Vector search finds passages with similar meaning. Keyword search (BM25) finds exact names, identifiers and rare terms that embeddings miss. Hybrid search runs both and fuses the ranked lists. Lance is an open-source columnar file format and table format for AI data, and LanceDB is the embedded database built on it. Both run inside the application process, much as SQLite does, rather than as a separate server. Lance's full-text search engine stores inverted indexes as Lance files next to the data. Fix correctness and performance bugs in its tokenizers, query planning and scoring, and measure retrieval quality and latency before and after. Two tracks: an open-source track in Lance and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Rust or Python (pylance bindings), data structures (hash maps, sorted lists, heaps), basic information retrieval (what a query and a ranked result list are).

**Why it is worth solving.** Hybrid keyword-plus-vector search is now standard across search and database products: [Elasticsearch](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion), [OpenSearch](https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/index/), [Azure AI Search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview), [MongoDB Atlas](https://www.mongodb.com/docs/atlas/atlas-vector-search/hybrid-search/), [Weaviate](https://weaviate.io/developers/weaviate/search/hybrid), [Qdrant](https://qdrant.tech/documentation/concepts/hybrid-queries/) and [Pinecone](https://docs.pinecone.io/guides/search/hybrid-search) all ship it, and most fuse results with [reciprocal rank fusion](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf). Embedded engines need it too: SQLite has [FTS5](https://www.sqlite.org/fts5.html), DuckDB has a [full-text search extension](https://duckdb.org/docs/stable/core_extensions/full_text_search), and LanceDB runs [hybrid search](https://docs.lancedb.com/search/hybrid-search) with RRF as the default. Keyword search still matters: on the [BEIR](https://arxiv.org/abs/2104.08663) benchmark, BM25 stays a strong baseline across domains where trained retrievers lose accuracy. The hard parts in an embedded, columnar engine are tokenizing code and multilingual text correctly, keeping indexes correct as data is appended and rewritten, and making queries that mean the same thing run equally fast.

**What students learn (technical)**

- Inverted indexes: token dictionaries, compressed posting lists, positions for phrase queries, and how Lance stores them as columnar files ([FTS index format](https://github.com/lance-format/lance/blob/main/docs/src/format/index/scalar/fts.md))
- BM25 and BM25F scoring, and top-k query evaluation that skips documents that cannot rank, using [WAND and MaxScore](https://github.com/lance-format/lance/blob/main/rust/lance-index/src/scalar/inverted/wand.rs)
- Tokenization and analysis: splitting code identifiers, Unicode normalization, n-grams, stop words and fuzzy matching ([tokenizers](https://github.com/lance-format/lance/tree/main/rust/lance-index/src/scalar/inverted/tokenizer))
- Query planning: Boolean, phrase and fuzzy queries, and why plans that return the same results can differ several-fold in cost
- Hybrid retrieval: fusing BM25 and vector results with reciprocal rank fusion, weighted score fusion and rerankers, and score normalization ([LanceDB rerankers](https://github.com/lancedb/lancedb/tree/main/python/python/lancedb/rerankers))
- Index maintenance in an embedded table format: partitions, appends, compaction and format compatibility across versions
- Measuring retrieval quality (nDCG@10, recall@k) and query latency as percentiles

**Track A: open source (Lance)**

- *Work area, not a fixed issue list.* Lance is growing. Issues and pull requests not written by bots went from 1,355 (May–Jul 2026) to 2,058 (Aug–Oct), and issues alone from 386 to 511. Items about full-text or hybrid search went from 135 to 162. About 160–190 new issues are opened each month. On 2026-11-21, 538 open issues had no assignee and no linked open pull request, and 39 of them are about full-text search. The repository needs no assignment: fork it, pick an issue and open a pull request. 76 people whose first commit came in Aug–Oct 2026 got pull requests merged in that period. Hybrid fusion code lives in [LanceDB](https://github.com/lancedb/lancedb), which is also growing (713 items in Aug–Oct against 331) and accepts outside pull requests. The issues below are examples. Teams pick their own in week 1 and announce them on the issue.
- *Example open, unassigned issues (2026-11-21):* [#10378 equivalent FTS queries run up to 12× slower depending on how the query tree is written](https://github.com/lance-format/lance/issues/10378) · [#9659 fuzzy AND match depends on word order](https://github.com/lance-format/lance/issues/9659) · [#5889 support brute-force FTS queries without an index](https://github.com/lance-format/lance/issues/5889) · [#4904 forward compatibility tests for FTS indexes](https://github.com/lance-format/lance/issues/4904) · [LanceDB #4601 hybrid rank normalization returns ranks instead of original scores](https://github.com/lancedb/lancedb/issues/4601)
- *Work:* reproduce two or three issues with a failing test, fix them, and measure latency and retrieval quality before and after with Lance's [FTS benchmark](https://github.com/lance-format/lance/blob/main/python/python/ci_benchmarks/benchmarks/test_fts_search.py) and BEIR datasets. Follow the repository's [contributing guide](https://github.com/lance-format/lance/blob/main/CONTRIBUTING.md) and [AGENTS.md](https://github.com/lance-format/lance/blob/main/AGENTS.md) (Conventional Commits titles, fmt and clippy, check for duplicate pull requests).
- *Deliverables:* merged fixes with tests; before-and-after measurements.

**Track B: self-contained**

- Build a hybrid retrieval harness on top of Lance and LanceDB. Index three or four [BEIR](https://github.com/beir-cellar/beir) datasets (for example [SciFact](https://huggingface.co/datasets/BeIR/scifact)) with both an FTS index and a vector index. Run BM25 alone, vectors alone, and hybrid with reciprocal rank fusion, weighted score fusion with score and rank normalization, and a cross-encoder reranker.
- Check the BM25 numbers against the [Pyserini](https://github.com/castorini/pyserini) BM25 baselines, then study how tokenizer settings (stemming, stop words, n-grams, identifier splitting on a code corpus) change quality.
- Add an update workload: append and delete documents between query batches, and measure how quality and latency drift before and after index optimization.
- *Deliverables:* the harness with tests; a report on nDCG@10, recall@100 and p50/p95/p99 latency for each method and dataset.

**Timeline**

1. Weeks 1–2: build Lance from source, create FTS and vector indexes from pylance, and run the FTS benchmark; pick and announce issues.
2. Weeks 3–5: reproduce chosen issues with failing tests (Track A) or load BEIR datasets and reproduce BM25 baselines (Track B).
3. Weeks 6–9: fix issues with tests (Track A) or add vector, hybrid, reranking and tokenizer experiments (Track B).
4. Weeks 10–11: measure quality and latency, including under updates.
5. Week 12: write up.

**Industry benchmark.** [BEIR](https://github.com/beir-cellar/beir) nDCG@10 and recall@100, compared with the published BM25 baselines reproduced by [Anserini](https://github.com/castorini/anserini) and Pyserini; query latency and throughput on the [search-benchmark-game](https://github.com/quickwit-oss/search-benchmark-game) workload, which Lance's own FTS CI benchmark follows, with [Tantivy](https://github.com/quickwit-oss/tantivy) or [Lucene](https://github.com/apache/lucene) as reference engines (Lance keeps Lucene comparison scripts in [benches/mem_wal/fts](https://github.com/lance-format/lance/tree/main/rust/lance/benches/mem_wal/fts)). Report percentiles, not averages.

**Team.** One student owns the build, datasets and benchmark setup, one the fixes or the fusion code, and one measurement and analysis. About 12–15 hours a week each.

**Who's hiring**

- *US:* [LanceDB](https://jobs.ashbyhq.com/lancedb/be8a0e53-8e8e-4493-9e64-a91c0d330fbd), [Pinecone](https://jobs.ashbyhq.com/pinecone/7ef089cb-a721-4ad8-a6d0-c390e64991d2), [turbopuffer](https://jobs.ashbyhq.com/turbopuffer/317f14bf-49dc-46ae-a4d8-6aea3fa41ecc)
- *India:* [Couchbase](https://job-boards.greenhouse.io/couchbaseinc/jobs/4726562006), [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8829029002)
- *Indian startups in this area:* [Mem0](https://inc42.com/buzz/mem0-raises-24-mn-to-scale-its-ai-memory-infrastructure/), [Subtl.AI](https://inc42.com/?p=451928)
- *Job listings, November 2026:* Rust: US 1,827, India 121; PostgreSQL: US 3,726, India 22,778 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: search and retrieval 1.4% → 2.0% and Rust 7.5% → 8.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).


**Job fit.** High for search, retrieval-infrastructure and database-engine roles. Barrier: medium.
