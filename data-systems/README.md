# Data systems for AI agents and retrieval: student guide

As of 2026-11-21

Five project specifications for teams of three students, each 12 weeks. Each project works in a growing open-source area of the data systems under AI agents and retrieval: hybrid search, agent memory, safe database access and concurrent writes in embedded databases. Each has two tracks: an open-source track that lands fixes upstream, and a self-contained track that needs no upstream merge. Each is measured against an industry benchmark. All run on a laptop; project 3 also needs LLM API credits and project 4 needs Docker.

## The problem worth solving

AI agents and retrieval-augmented generation read and write data constantly. The data layer decides whether they find the right documents, remember what changed, stay inside what they were allowed to touch, and keep working when many agents write at once.

- **Hybrid search is now standard.** Keyword (BM25) and vector search are run together and fused, inside Postgres or inside an embedded columnar engine (projects 1, 2).
- **Agents need memory that knows time.** Facts change, so a memory layer must answer both "now" and "as of then" questions (project 3).
- **Database access by agents must be safe.** Text-to-SQL and MCP tools have to find the right tables, return correct answers and never change data they were only meant to read (project 4).
- **Many agents write at once.** Embedded databases built for one writer need multi-version concurrency control to serve per-agent workloads (project 5).

## Projects

1. [Hybrid search inside Postgres: BM25 and vector ranking with ParadeDB](01-hybrid-search-postgres.md) · Advanced · laptop · Track A: ParadeDB · BEIR, MS MARCO, VectorDBBench
2. [Full-text and hybrid search in an embedded vector database: Lance and LanceDB](02-lance-hybrid-search.md) · Intermediate · laptop · Track A: Lance · BEIR against Anserini BM25 baselines, search-benchmark-game
3. [Agent memory: time-aware knowledge graphs and hybrid retrieval with Cognee](03-agent-memory.md) · Intermediate · laptop and LLM API credits · Track A: Cognee · LongMemEval
4. [Safe database access for AI agents: MCP database tools and text-to-SQL](04-mcp-database-tools.md) · Beginner to intermediate · laptop with Docker · Track A: MCP Toolbox for Databases · BIRD, Spider 2.0-Lite
5. [Concurrent writes for agent databases: MVCC and transaction isolation in an SQLite-compatible engine](05-mvcc-agent-databases.md) · Advanced · laptop · Track A: Turso · TPC-C, Elle

Each project file lists what students learn, both tracks, a timeline, the benchmark, companies hiring in the US and India, and job-listing counts.

## Getting started

1. **Pick issues in week 1.** Example issues in each project were open and unassigned on 2026-11-21. They are examples; choose current ones with the maintainers.
2. **Check each project's contribution rules.** Some projects require a signed CLA, and some set rules on AI-generated pull request descriptions.
3. **Talk to maintainers first.** Comment on the issue before writing code, so a maintainer expects the pull request.

## How hiring managers will judge the work

- **Bring:** merged pull requests with your names, relevance or throughput numbers with the exact command to reproduce them, and a short write-up of what did not work.
- **Prepare to explain:** how your system stays correct when data changes or two writers collide, and how it stops an agent from reading or changing data it should not.
