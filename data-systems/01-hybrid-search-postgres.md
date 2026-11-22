# Hybrid search inside Postgres: BM25 and vector ranking with ParadeDB

**12 weeks · laptop.** Search systems for AI agents and retrieval-augmented generation find documents in two ways. Keyword search (BM25) catches exact names, codes and rare words. Vector search catches meaning even when the words differ. Hybrid search runs both and fuses the two ranked lists. Many teams already keep their data in Postgres, and they want this inside the database, together with ordinary SQL filters and transactions, without running a separate search engine. ParadeDB is an open-source Postgres extension that adds a BM25 index, vector search and hybrid ranking. Work on its scoring, filtered vector search and fusion code, and measure relevance and latency before and after. Two tracks: an open-source track in ParadeDB and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Rust, SQL and Postgres basics (tables, indexes, EXPLAIN), data structures (inverted indexes, heaps, hash tables), basic probability.

**Why it is worth solving.** Hybrid keyword-plus-vector ranking is now a standard feature across search products. Elasticsearch fuses result lists with [reciprocal rank fusion](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion). [OpenSearch](https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/index/) normalizes and combines the scores of each query clause. [Azure AI Search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview), [Weaviate](https://docs.weaviate.io/weaviate/search/hybrid) and [Pinecone](https://docs.pinecone.io/guides/search/hybrid-search) all ship hybrid queries. In Postgres the usual recipe is assembled by hand. The [pgvector README](https://github.com/pgvector/pgvector#hybrid-search) and [Supabase](https://supabase.com/docs/guides/ai/hybrid-search) show running a vector query and a full-text query separately, then fusing them in SQL. Postgres's built-in text ranking is not BM25: its ranking functions "do not use any global information" ([docs](https://www.postgresql.org/docs/current/textsearch-controls.html)), such as how rare a word is across the table. The hard parts are scoring that stays correct under SQL filters, partitions and query plans; vector search that stays fast when a filter removes most rows; and fusion that beats a simple rank merge.

**What students learn (technical)**

- Inverted indexes and BM25 scoring: term frequency, inverse document frequency and length normalization ([Tantivy](https://github.com/quickwit-oss/tantivy), the search library ParadeDB builds on; [ParadeDB scoring](https://www.paradedb.com/docs/reference/full-text/score))
- Approximate nearest-neighbour search with IVF clustering and quantization, and the trade-off between recall and latency ([vector tuning](https://www.paradedb.com/docs/reference/vector/tuning))
- Filtered vector search: when to apply a SQL filter before, during or after the vector probe ([filter-aware vector search](https://www.paradedb.com/blog/filter-aware-vector-search))
- Result fusion: reciprocal rank fusion ([Cormack et al.](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf)) against score normalization and weighted combination ([fusion analysis](https://arxiv.org/abs/2210.11934); [ParadeDB RRF](https://www.paradedb.com/docs/reference/hybrid/rrf))
- How a Postgres extension plugs into the planner and executor: index access methods ([index AM API](https://www.postgresql.org/docs/current/indexam.html)), [custom scans](https://www.postgresql.org/docs/current/custom-scan.html), cost estimates and Top-K pushdown, built with [pgrx](https://github.com/pgcentralfoundation/pgrx)
- Corpus statistics across partitions and segments, and why a score can depend on the query plan
- Measuring relevance (nDCG@10, recall@k) and latency percentiles on standard datasets

**Track A: open source (ParadeDB)**

- *Work area, not a fixed issue list.* ParadeDB is growing. Issues and pull requests not written by bots went from 743 (May–Jul 2026) to 1,058 (Aug–Oct), and issues alone from 192 to 249. Vector and hybrid items went from 59 to 79, with 101 more in November 1–21 alone. On 2026-11-21, 180 open issues had no assignee and no linked open pull request. New issues arrive at 49–131 a month. Pull requests from more than 30 authors outside the ParadeDB organization were merged in Aug–Oct. Outside contributors claim an issue by commenting `/take` and may have one pull request open at a time ([CONTRIBUTING](https://github.com/paradedb/paradedb/blob/main/CONTRIBUTING.md)). The issues below are examples: pick and claim yours in week 1, and post a short design on feature issues before writing code.
- *Example open, unassigned issues (2026-11-21):* [#7589 better hybrid search than RRF with a CTE](https://github.com/paradedb/paradedb/issues/7589) · [#7418 reduce range-filter cost in filtered vector search](https://github.com/paradedb/paradedb/issues/7418) · [#5692 support pgvector halfvec (fp16) in the vector index](https://github.com/paradedb/paradedb/issues/5692) · [#7507 an equality filter adds a BM25 term to the score](https://github.com/paradedb/paradedb/issues/7507) · [#3284 normalize scores across partitioned indexes](https://github.com/paradedb/paradedb/issues/3284)
- *Work:* take two or three issues to merged pull requests. Bug fixes need a reproducer and a regression test that fails before the fix. Performance changes need before-and-after results from ParadeDB's [benchmark suite](https://github.com/paradedb/paradedb/tree/main/benchmarks), which runs on the Cohere, Hacker News and MS MARCO datasets. Maintainers may take #7589 themselves (it is high priority), so ask on the issue before starting it.
- *Deliverables:* merged fixes with tests; before-and-after relevance or latency measurements.

**Track B: self-contained**

- Build a hybrid search harness on plain Postgres with [pgvector](https://github.com/pgvector/pgvector) and [Postgres full-text search](https://www.postgresql.org/docs/current/textsearch.html). Add a BM25 scorer in SQL or a small extension, using a table of document frequencies, and compare it with Postgres's built-in ranking.
- Implement three fusion methods: reciprocal rank fusion, min-max or z-score normalization with a weighted sum, and a reranking pass over the fused top 100. Run the same queries through ParadeDB's pg_search and compare them.
- Add SQL filters that keep 10%, 1% and 0.1% of rows, and measure how each design's recall and latency change as the filter tightens.
- *Deliverables:* the harness with tests; a report on nDCG@10, recall@100 and p50/p95/p99 latency for each design and filter level.

**Timeline**

1. Weeks 1–2: build pg_search from source ([pg_search README](https://github.com/paradedb/paradedb/blob/main/pg_search/README.md)), create BM25 and vector indexes, run a hybrid query ([how hybrid search works](https://www.paradedb.com/docs/concepts/hybrid/overview)) and read its EXPLAIN plan; claim issues (Track A) or load a BEIR dataset (Track B).
2. Weeks 3–5: reproduce the chosen issues and post designs (Track A), or build the BM25 scorer and the vector branch (Track B).
3. Weeks 6–9: fix the issues with tests (Track A), or add the fusion methods, filters and the pg_search comparison (Track B).
4. Weeks 10–11: measure relevance and latency at several dataset sizes and filter levels.
5. Week 12: write up.

**Industry benchmark.** [BEIR](https://github.com/beir-cellar/beir) ([paper](https://arxiv.org/abs/2104.08663)): 18 retrieval datasets scored by nDCG@10, the standard test of whether ranking generalizes beyond one domain. Use [MS MARCO](https://microsoft.github.io/msmarco/) passage ranking (MRR@10) at larger scale. [VectorDBBench](https://github.com/zilliztech/VectorDBBench) measures filtered vector search as recall against queries per second, on the same Cohere dataset ParadeDB's CI uses. [ANN-Benchmarks](https://github.com/erikbern/ann-benchmarks) gives recall-latency curves for unfiltered nearest-neighbour search. Report percentiles, not averages.

**Team.** One student owns the Postgres build, datasets and benchmark runs, one the fixes or the scorer and fusion code, and one relevance evaluation and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Pinecone](https://jobs.ashbyhq.com/pinecone/7ef089cb-a721-4ad8-a6d0-c390e64991d2), [Zilliz](https://jobs.ashbyhq.com/zilliz/a1668ee9-b8ed-473f-9337-65d775a83da3), [Elastic](https://job-boards.greenhouse.io/elastic/jobs/8407503)
- *India:* [Yugabyte](https://job-boards.greenhouse.io/yugabyte/jobs/4727518006), [Exa](https://jobs.ashbyhq.com/exa/8dc40d41-c1f3-4796-aed7-b614bcef1d72)
- *Indian startups in this area:* [Mem0](https://inc42.com/buzz/mem0-raises-24-mn-to-scale-its-ai-memory-infrastructure/), [SiftHub](https://www.outlookbusiness.com/companies/ai-platform-sifthub-raises-55-million-led-by-matrix-partners-india-and-blume-ventures)
- *Job listings, November 2026:* PostgreSQL: US 3,726, India 22,778; Rust: US 1,827, India 121 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: Postgres 14.3% → 18.6% and search and retrieval 1.4% → 2.0% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for search, retrieval-infrastructure and database-engine roles. Barrier: high (Rust, Postgres internals and information retrieval).
