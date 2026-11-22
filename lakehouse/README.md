# Lakehouse and data platform projects: student guide

As of 2026-11-21

Eight project specifications for teams of three students, each 12 weeks. Each project works in a growing open-source area of the lakehouse: Apache Spark, open table formats (Delta Lake and Apache Iceberg), catalogs, agent tracing, serverless Postgres and vectorized execution. The projects follow the areas Databricks and the wider data-platform industry build. Each has two tracks: an open-source track that lands fixes upstream, and a self-contained track that needs no upstream merge. Each is measured against an industry benchmark. All run on a laptop; project 6 also needs LLM API credits, and project 8 needs a 16-core machine or cloud VM for its largest runs.

## The problem worth solving

Analytics and AI data now sit in open table formats in object storage, governed by a catalog and processed by engines such as Spark. Data platforms compete on the same problems: run user code remotely and fast, keep tables correct and quick to scan, govern who can read what, and keep databases and agents observable.

- **Spark has to be fast and reachable from anywhere.** Thin clients over Spark Connect, Arrow-based Python UDFs and native vectorized operators are how platforms expose and speed up Spark (projects 1, 2, 8).
- **Open table formats are the shared storage layer.** Commits must stay correct under concurrent writers, and scans must skip as much data as possible as tables age (projects 3, 4).
- **The catalog is the governance layer.** It decides which tables exist, who may access them and which commit is current, now through the Iceberg REST API (project 5).
- **Agents and databases need the same operational care.** Agent runs are traced and judged, and Postgres is split into compute and durable storage (projects 6, 7).

## Projects

1. [Spark Connect client parity and observability: thin clients, plan diffs and RPC tracing](01-spark-connect-parity.md) · Beginner to intermediate · laptop · Track A: Apache Spark (Connect) · TPC-H
2. [Arrow Python UDF performance in Spark: serialization, vectorized UDFs and per-call profiling](02-spark-arrow-python-udfs.md) · Intermediate · laptop · Track A: Apache Spark · Spark's ASV suite, TPC-DS
3. [Delta Lake in Rust: commit validation, transaction log and deletion vectors](03-delta-kernel-rust.md) · Advanced · laptop · Track A: delta-kernel-rs · Delta Acceptance Tests, TPC-DS
4. [Iceberg in Rust: scan planning, file pruning, compaction and Delta interoperability](04-iceberg-rust-pruning.md) · Intermediate to advanced · laptop · Track A: apache/iceberg-rust · TPC-H, TPC-DS, LST-Bench
5. [Catalogs as the governance layer: managed tables, credential vending and the Iceberg REST API in Unity Catalog](05-unity-catalog-iceberg-rest.md) · Intermediate · laptop with Docker · Track A: Unity Catalog · Iceberg REST Compatibility Kit, Polaris benchmarks
6. [Tracing and judging AI agents: OpenTelemetry spans and calibrated LLM judges in MLflow](06-mlflow-agent-tracing.md) · Intermediate · laptop plus LLM API credits · Track A: MLflow · tau-bench, AgentRewardBench, TRAIL
7. [Serverless Postgres with separated storage and compute: WAL durability, page servers and branching](07-serverless-postgres-storage.md) · Advanced · laptop, optional small cloud VM · Track A: OrioleDB · pgbench, BenchBase TPC-C
8. [Vectorized execution for Spark: native operators with DataFusion Comet](08-vectorized-spark-comet.md) · Advanced · laptop, 16-core machine or cloud VM for SF100 · Track A: Apache DataFusion Comet · TPC-H, TPC-DS, ClickBench

Each project file lists what students learn, both tracks, a timeline, the benchmark, companies hiring in the US and India, and job-listing counts.

## Getting started

1. **Pick issues in week 1.** Example issues in each project were open and unassigned on 2026-11-21. They are examples; choose current ones with the maintainers.
2. **Check each project's contribution rules.** Spark work starts from a JIRA ticket; projects variously require an ICLA, DCO sign-off or a CLA, and several set AI policies, from disclosure to rejecting AI-generated pull requests.
3. **Talk to maintainers first.** Comment on the issue or ticket before writing code, so a maintainer expects the pull request.

## How hiring managers will judge the work

- **Bring:** merged pull requests with your names, benchmark results (medians over repeated runs) with the exact command to reproduce them, and a short write-up of what did not work.
- **Prepare to explain:** what happens when two writers commit to the same table at once, and how you showed your change returns the same results as before.
