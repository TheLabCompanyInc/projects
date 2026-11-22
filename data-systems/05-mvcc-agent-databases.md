# Concurrent writes for agent databases: MVCC and transaction isolation in an SQLite-compatible engine

**12 weeks · laptop.** AI agents keep their memory, tool results and checkpoints in small embedded databases, often one database per agent, and many agents write at the same time. SQLite, the standard embedded database, allows only one writer at a time. Multi-version concurrency control (MVCC) removes that limit. Each write creates a new row version, each transaction reads a consistent snapshot, and conflicting writes are detected at commit. Old versions must then be garbage-collected and checkpointed back to disk without losing data. Turso is an open-source, SQLite-compatible database in Rust with an MVCC mode that allows concurrent writers. Fix correctness and performance bugs in its isolation, conflict detection, garbage collection and checkpointing, and measure throughput and abort rates under concurrent writers. Two tracks: an open-source track in Turso and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Rust, database basics (transactions, B-trees, write-ahead logging), concurrency basics (threads, locks, atomics).

**Why it is worth solving.** Agent platforms across the industry give each agent its own small database. Cloudflare's Agents SDK gives "each agent instance ... its own SQLite database" ([docs](https://developers.cloudflare.com/agents/concepts/what-are-agents/)). The OpenAI Agents SDK stores conversation memory in a [SQLiteSession](https://openai.github.io/openai-agents-python/sessions/), and LangGraph saves agent state through a [SQLite checkpointer](https://pypi.org/project/langgraph-checkpoint-sqlite/). Agents also create databases themselves: Neon reported that over 80 percent of its databases were "created automatically by AI agents rather than by humans" ([press release](https://www.databricks.com/company/newsroom/press-releases/databricks-agrees-acquire-neon-help-developers-deliver-ai-systems)). In SQLite's WAL mode "there can only be one writer at a time" ([docs](https://www.sqlite.org/wal.html)). SQLite's own experimental [BEGIN CONCURRENT](https://sqlite.org/src/doc/begin-concurrent/doc/begin_concurrent.md) branch allows several writers but uses page-level locking and still serializes COMMIT. Row-level MVCC is the standard alternative in server databases ([PostgreSQL isolation](https://www.postgresql.org/docs/current/transaction-iso.html)). The hard parts in an embedded engine are keeping snapshots correct while versions are garbage-collected, deciding what to do on a write conflict, and checkpointing versions to the file without blocking writers or losing commits on a crash.

**What students learn (technical)**

- Isolation levels and the anomalies each forbids: dirty read, lost update, write skew, read-only anomalies ([A Critique of ANSI SQL Isolation Levels](https://arxiv.org/abs/cs/0701157), [Jepsen consistency map](https://jepsen.io/consistency))
- Main-memory MVCC: row versions with begin and end timestamps, visibility rules and commit validation ([Larson et al., PVLDB 2011](https://www.vldb.org/pvldb/vol5/p298_per-akelarson_vldb2012.pdf), the design Turso's MVCC follows)
- Snapshot isolation and optimistic concurrency: row-level write-write conflict detection, aborts, and when automatic retry is safe ([Turso transactions](https://github.com/tursodatabase/turso/blob/main/docs/manual.md))
- Making snapshot isolation serializable by tracking read-write dependencies ([Serializable Snapshot Isolation in PostgreSQL](https://arxiv.org/abs/1208.4179))
- Garbage collection of old versions: low-water marks, reader pins, memory bounds ([Turso MVCC GC](https://github.com/tursodatabase/turso/blob/main/docs/internals/mvcc/GC.md), [PostgreSQL vacuum](https://www.postgresql.org/docs/current/routine-vacuuming.html))
- Logical logs, checkpointing versions into the B-tree, group commit and crash recovery ([design](https://github.com/tursodatabase/turso/blob/main/docs/internals/mvcc/DESIGN.md), [recovery semantics](https://github.com/tursodatabase/turso/blob/main/docs/internals/mvcc/RECOVERY_SEMANTICS.md))
- Checking isolation with transaction histories ([Elle](https://github.com/jepsen-io/elle)) and measuring throughput, abort rate and tail latency under contention

**Track A: open source (Turso)**

- *Work area, not a fixed issue list.* Turso is growing. Issues and pull requests not written by bots went from 1,381 (May–Jul 2026) to 2,449 (Aug–Oct), and issues alone from 395 to 898. MVCC work held steady: 293 MVCC issues and pull requests in May–Jul, 278 in Aug–Oct. New MVCC issues rose from 6 in August to 20 in September, 34 in October, and 36 in November 1–20. On 2026-11-21, 42 open MVCC issues had no assignee and no linked open pull request. Outside contributors land work: 92 outside authors had 302 pull requests merged in Aug–Oct, including 28 MVCC pull requests from 8 authors. The issues below are examples, so re-pick in week 1.
- *How the project takes contributions* ([CONTRIBUTING](https://github.com/tursodatabase/turso/blob/main/CONTRIBUTING.md)). Claiming an issue does not reserve it. Maintainers ask outside contributors not to send fixes they do not understand, especially in MVCC. A bug report with a failing test counts as a contribution and is credited in the fixing commit. Pull requests should be small, split into commits, and include regression tests that fail without the change. Post a reproducer and a proposed design on the issue before writing the fix.
- *Example open, unassigned issues (2026-11-21):* [#6338 retry a transaction automatically on a write-write conflict](https://github.com/tursodatabase/turso/issues/6338) · [#7486 a SELECT can return a row from a writer that later aborts](https://github.com/tursodatabase/turso/issues/7486) · [#7457 pool the memory for row version chains](https://github.com/tursodatabase/turso/issues/7457) · [#9284 a dropped trigger or view comes back after a checkpoint](https://github.com/tursodatabase/turso/issues/9284) · [#7159 MVCC commit is slow under concurrent writers](https://github.com/tursodatabase/turso/issues/7159)
- *Work:* reproduce two or three issues as deterministic tests, using the yield-point tests or the [concurrent simulator](https://github.com/tursodatabase/turso/tree/main/testing/concurrent-simulator). Fix them with regression tests, check with the project's [Elle workflow](https://github.com/tursodatabase/turso/blob/main/.github/workflows/elle.yml), and measure performance issues such as #7159 with the [TPC-C harness](https://github.com/tursodatabase/turso/tree/main/perf/tpc-c) before and after.
- *Deliverables:* merged fixes, or reports with failing tests that maintainers accept; before-and-after Elle results and throughput measurements.

**Track B: self-contained**

- Build a small transactional key-value store in Rust or Go with main-memory MVCC. Each row keeps a version chain with begin and end timestamps. Readers see a snapshot. Writers conflict at row level, and the first committer wins. Add a logical log with group commit, a checkpoint that writes committed versions to a base file, and garbage collection driven by the oldest active snapshot.
- Add serializable mode by tracking read-write dependencies, and an optional automatic retry for transactions that have not returned results yet. Inject crashes at every log and checkpoint step, and check that recovery keeps exactly the committed transactions.
- Run an agent-like workload: thousands of small per-agent stores, plus one shared store with 1 to 64 concurrent writers and skewed keys. Compare three designs: a single writer lock (SQLite WAL style), page-level optimistic commits (SQLite BEGIN CONCURRENT style), and row-level MVCC.
- *Deliverables:* the store with tests; Elle and Hermitage checks for each isolation level; a report on throughput, abort rate, p99 latency and memory for each design as writers and contention grow.

**Timeline**

1. Weeks 1–2: build Turso, enable MVCC and run concurrent `BEGIN CONCURRENT` transactions by hand; run the Elle workflow and the TPC-C harness locally; choose issues and post reproducers (Track A), or write the version-chain store with snapshot reads (Track B).
2. Weeks 3–5: agree designs on the issues and turn reproducers into deterministic tests (Track A); add conflict detection, the logical log and recovery (Track B).
3. Weeks 6–9: fix the issues with regression tests (Track A); add garbage collection, checkpointing, serializable mode and crash injection (Track B).
4. Weeks 10–11: run Elle, Hermitage cases and TPC-C or YCSB at several writer counts.
5. Week 12: write up.

**Industry benchmark.** [TPC-C](https://www.tpc.org/tpcc/) throughput and abort rate at increasing writer counts, run with Turso's [TPC-C harness](https://github.com/tursodatabase/turso/tree/main/perf/tpc-c) or [BenchBase](https://github.com/cmu-db/benchbase/tree/main/config/sqlite) (TPC-C and YCSB with SQLite configs). [Elle](https://github.com/jepsen-io/elle) list-append and rw-register checks, as in Turso's CI, with zero anomalies at the claimed level ([paper](https://arxiv.org/abs/2003.10554)). The [Hermitage](https://github.com/ept/hermitage) test cases (G0, G1a–c, OTV, PMP, P4, G-single, G2-item, G2), with results compared against the published tables for PostgreSQL and other databases.

**Team.** One student owns the test setup, simulator and Elle checks, one the fixes or the MVCC store, and one benchmarks and crash testing. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Supabase](https://jobs.ashbyhq.com/supabase/7c5eb3fc-1087-4c1c-b3a2-a19fe01dd259), [Cockroach Labs](https://www.cockroachlabs.com/careers/job/?gh_jid=8328236), [MotherDuck](https://jobs.ashbyhq.com/MotherDuck/111fd8f5-a8ad-4aa4-937f-79da7c2184db)
- *India:* [Yugabyte](https://job-boards.greenhouse.io/yugabyte/jobs/4727518006), [MongoDB](https://www.mongodb.com/careers/job/?gh_jid=8358101)
- *Indian startups in this area:* [Tessell](https://www.entrepreneur.com/en-in/news-and-trends/tessell-raises-usd-60-mn-series-b-to-drive-ai-led/489811), [e6data](https://entrackr.com/2024/09/e6data-raises-10-mn-in-series-a-round-led-by-accel)
- *Job listings, November 2026:* PostgreSQL: US 3,726, India 22,778; Rust: US 1,827, India 121 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: AI agents 10.6% → 20.3% and Rust 7.5% → 8.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for database-engine, storage and agent-infrastructure roles. Barrier: high (concurrency control, recovery and Rust).
