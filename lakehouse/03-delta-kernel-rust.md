# Delta Lake in Rust: commit validation, transaction log and deletion vectors

**12 weeks · laptop.** A lakehouse table is a folder of Parquet files plus a transaction log. Each commit is a numbered JSON file that adds or removes files, and readers rebuild the current table by replaying the log. Delta Lake is the most widely used format of this kind. Writers coordinate through optimistic concurrency: each writer reads a version, prepares its changes, and tries to create the next log file. If another writer got there first, it checks for conflicts and retries. Deletion vectors mark deleted rows inside a Parquet file without rewriting it. Every engine that reads or writes Delta must get these rules exactly right, or tables are silently corrupted. delta-kernel-rs is the open-source Rust library that engines such as DuckDB build on to read and write Delta. Work on its commit validation, log replay and deletion-vector code, and test it against the Delta protocol's acceptance tests. Two tracks: an open-source track in delta-kernel-rs and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Rust, SQL basics, data structures (hash maps, bitmaps, sorted merges), file formats at a basic level (what Parquet and JSON are), basic concurrency (atomic operations, races).

**Why it is worth solving.** Open table formats are now the shared storage layer for analytics and AI data across the industry. The [Delta protocol](https://github.com/delta-io/delta/blob/master/PROTOCOL.md) is implemented by Databricks, by Microsoft Fabric ([Delta interoperability](https://learn.microsoft.com/en-us/fabric/fundamentals/delta-lake-interoperability)), by Trino ([Delta Lake connector](https://trino.io/docs/current/connector/delta-lake.html)), by Polars ([scan_delta](https://docs.pola.rs/api/python/stable/reference/api/polars.scan_delta.html)) and by DuckDB, whose [Delta extension](https://github.com/duckdb/duckdb-delta) is built on delta-kernel-rs. Deletion vectors are not unique to Delta: the [Apache Iceberg spec](https://iceberg.apache.org/spec/) has them too. Delta tables also feed AI systems directly. Databricks Vector Search keeps an index in sync with a Delta table ([Delta Sync Index](https://docs.databricks.com/aws/en/vector-search/vector-search)), so a bad commit reaches retrieval results as well as dashboards. delta-kernel-rs's own [AI policy](https://github.com/delta-io/delta-kernel-rs/blob/main/AI_POLICY.md) explains the risk: "A subtle bug can cause data loss or corruption for downstream connectors." The hard parts are:
- Rejecting invalid commits before they land: statistics that contradict each other, deletion-vector counts larger than the file, metadata that needs a protocol feature the table does not have.
- Replaying a long log correctly when the same file is added more than once.
- Keeping checkpoint and checksum (CRC) files consistent with the log they summarize.

**What students learn (technical)**

- Log-structured table metadata: actions (add, remove, metaData, protocol), log replay and reconciliation, and file identity by path plus deletion vector ([protocol](https://github.com/delta-io/delta/blob/master/PROTOCOL.md))
- Optimistic concurrency control: read version, commit attempt, conflict detection and retry, and why storage needs atomic put-if-absent ([Delta concurrency control](https://docs.delta.io/latest/concurrency-control.html); [Delta Lake, VLDB 2020](https://www.vldb.org/pvldb/vol13/p3411-armbrust.pdf))
- Deletion vectors: roaring-bitmap encoding, cardinality, and how readers merge them with file statistics ([protocol section](https://github.com/delta-io/delta/blob/master/PROTOCOL.md#deletion-vectors); [Delta docs](https://docs.delta.io/latest/delta-deletion-vectors.html); [roaring-rs](https://github.com/RoaringBitmap/roaring-rs))
- Checkpoints and CRC files: summaries of the log that must agree with replay, and how to validate them incrementally
- Data skipping with min/max and null-count statistics, and the `tightBounds` rules for when statistics may be loose
- Protocol feature gating: reader and writer features, and which table properties require which features
- Testing a protocol implementation: acceptance corpora, property-based testing ([proptest](https://github.com/proptest-rs/proptest)) and fuzzing ([cargo-fuzz](https://github.com/rust-fuzz/cargo-fuzz))

**Track A: open source (delta-kernel-rs)**

- *Work area, not a fixed issue list.* delta-kernel-rs is growing. Issues and pull requests not written by bots went from 538 (May–Jul 2026) to 720 (Aug–Oct), with 312 more in November 1–21. Items whose titles mention commits, transactions, conflicts or checkpoints went from 77 to 142, and deletion-vector items from 7 to 17. On 2026-11-21, 293 open issues had no assignee and no linked open pull request. New issues arrive at 28–53 a month.
- *Who reviews.* Most work comes from collaborators, many of them at Databricks. Only 10 pull requests from 10 authors without collaborator status were merged in Aug–Oct.
- *Contribution rules.* There is no CLA. Every pull request needs two code-owner approvals. For anything beyond a trivial fix, the [contributing guide](https://github.com/delta-io/delta-kernel-rs/blob/main/CONTRIBUTING.md) asks for an issue with a design sketch first, then a draft prototype, then small pull requests. Contributors who review other open pull requests get reviewed faster. The [AI policy](https://github.com/delta-io/delta-kernel-rs/blob/main/AI_POLICY.md) allows AI tools, but you must understand every line, write your own pull request description, and flag the parts you are unsure of.
- *Claiming issues.* There is no self-assignment, so comment on the issue in week 1 with your plan.
- *Example open, unassigned issues (2026-11-21):* [#3996 validate deletion-vector cardinality bounds before commit](https://github.com/delta-io/delta-kernel-rs/issues/3996) · [#3997 validate AddFile statistics consistency before commit](https://github.com/delta-io/delta-kernel-rs/issues/3997) · [#3998 validate metadata requirements against protocol feature support](https://github.com/delta-io/delta-kernel-rs/issues/3998) · [#3819 compute and write deletion-vector totals in CRC files](https://github.com/delta-io/delta-kernel-rs/issues/3819) · [#2945 data skipping can resurrect an older Add during log replay](https://github.com/delta-io/delta-kernel-rs/issues/2945)
- *Alternate:* [delta-io/delta-rs](https://github.com/delta-io/delta-rs), the Rust and Python Delta library behind the `deltalake` package. It is also growing: 170 issues and pull requests in May–Jul 2026, 332 in Aug–Oct. It merged 88 pull requests from 35 outside authors in Aug–Oct. Commenting `take` on an issue assigns it to you. Commits need a DCO sign-off. Its [AI policy](https://github.com/delta-io/delta-rs/blob/main/CONTRIBUTING.md) asks you to disclose AI use. On 2026-11-21 it had 63 open issues with no assignee and no linked open pull request. Choose delta-rs if your team wants faster outside review.
- *Work:* take two or three issues to merged pull requests. Validation and bug fixes need a test that fails before the change. Use a hand-built log for this, or a new DAT case ([authoring guide](https://github.com/delta-incubator/dat/blob/main/workload-generator/README.md)). Changes on hot paths such as #3997 need before-and-after numbers from the kernel's [benchmark crate](https://github.com/delta-io/delta-kernel-rs/tree/main/benchmarks).
- *Deliverables:* merged fixes with tests; any new DAT cases; before-and-after benchmark results.

**Track B: self-contained**

- Build a small table format in Rust with these pieces:
  - Parquet data files.
  - A JSON transaction log that uses Delta's add, remove, metaData and protocol actions.
  - Commits through atomic put-if-absent, using a local filesystem and an S3-compatible store such as MinIO.
  - Conflict detection and retry for concurrent appends and deletes.
- Add deletion vectors as roaring bitmaps, checkpoints, and a validator that rejects bad commits. Bad commits include impossible statistics, cardinality larger than the record count, and features the protocol does not enable.
- Check conformance:
  - Read the [Delta Acceptance Tests (DAT)](https://github.com/delta-incubator/dat) corpus and compare the results with the expected output.
  - Write tables that delta-kernel-rs and DuckDB can read back.
  - Run a concurrency stress test with many writers and injected failures. After every run, check that log replay gives the same answer as a serial history ([consistency models](https://jepsen.io/consistency)).
- *Deliverables:* the library with tests; a conformance report covering which DAT cases pass and which fail, and why; a report on commit throughput and conflict-retry rates as the number of writers grows.

**Timeline**

1. Weeks 1–2: build delta-kernel-rs ([API docs](https://docs.rs/delta_kernel/latest/delta_kernel/)), run its [acceptance tests](https://github.com/delta-io/delta-kernel-rs/tree/main/acceptance) against DAT, and read the protocol sections on actions, deletion vectors and checkpoints. Claim issues and post designs (Track A), or write the action types and log reader (Track B).
2. Weeks 3–5: reproduce the chosen issues with failing tests (Track A), or build commits with put-if-absent and conflict retry (Track B).
3. Weeks 6–9: implement the fixes and respond to review (Track A), or add deletion vectors, checkpoints, the validator and the DAT runner (Track B).
4. Weeks 10–11: benchmark the changes (Track A), or run the concurrency stress test and the delta-kernel-rs and DuckDB read-back checks (Track B).
5. Week 12: write up.

**Industry benchmark.** The [Delta Acceptance Tests (DAT)](https://github.com/delta-incubator/dat) are the protocol's shared conformance corpus. They contain tables generated by Spark with expected reads, and delta-kernel-rs runs them in CI. Report pass and fail counts per case. For performance, use [TPC-DS](https://www.tpc.org/tpcds/), the standard decision-support benchmark for lakehouse engines. Run it at a small scale factor to time log replay and data skipping. [LST-Bench](https://github.com/microsoft/lst-bench) adds workloads that measure table-format maintenance over time, such as repeated updates, deletes and compaction. Report percentiles, not averages.

**Team.** One student owns the build, the DAT corpus and the benchmarks; one owns the fixes or the commit and concurrency code; one owns deletion vectors, validation tests and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8815669002), [MotherDuck](https://jobs.ashbyhq.com/MotherDuck/111fd8f5-a8ad-4aa4-937f-79da7c2184db), [Starburst](https://job-boards.greenhouse.io/starburst/jobs/5361682008)
- *India:* [Databricks Bengaluru](https://databricks.com/company/careers/open-positions/job?gh_jid=8829029002), [Fivetran](https://www.fivetran.com/careers/job?gh_jid=8046982003)
- *Indian startups in this area:* [e6data](https://www.entrepreneur.com/en-in/news-and-trends/accel-and-beenext-back-data-intelligence-platform-e6data/480021), [Atlan](https://jobs.ashbyhq.com/atlan/20fe5046-b287-40f6-990f-842ad75526e5)
- *Job listings, November 2026:* Databricks: US 3,265, India 6,375; Spark: US 3,136, India up to 19,849; Rust: US 1,827, India 121 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: open table formats 0.3% → 0.6% and Rust 7.5% → 8.5% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for lakehouse storage, table-format, query-engine and data-ingestion roles. Barrier: high (Rust, the Delta protocol and concurrency).
