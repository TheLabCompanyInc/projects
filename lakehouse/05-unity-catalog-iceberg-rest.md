# Catalogs as the governance layer: managed tables, credential vending and the Iceberg REST API in Unity Catalog

**12 weeks · laptop (Docker; optional cloud object storage).** A lakehouse keeps tables as open files (Delta Lake or Apache Iceberg) in object storage. A catalog decides which tables exist, who may read or write them, and which commit is the current version. Engines such as Spark, Trino and DuckDB, and AI agents that call governed functions as tools, all go through it. Two things have made the catalog central. First, the Iceberg REST catalog API gives every engine one protocol for listing, creating and committing tables. Second, credential vending means the catalog hands each client short-lived storage credentials scoped to one table, so no engine needs standing access to the bucket. Unity Catalog OSS is the open-source catalog under the LF AI and Data Foundation that implements both, together with managed tables whose commits go through the catalog. Work on its Iceberg REST endpoints, credential handling and managed-table code, and measure conformance and behaviour under concurrent commits. Two tracks: an open-source track in Unity Catalog and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Java or Scala, HTTP and REST APIs, SQL basics, Docker, basic cloud storage concepts (buckets, IAM roles, temporary credentials).

**Why it is worth solving.** The Iceberg REST catalog API is now how the industry exposes lakehouse tables. AWS Glue ([Iceberg REST endpoint](https://docs.aws.amazon.com/glue/latest/dg/connect-glu-iceberg-rest.html)), Amazon S3 Tables ([open-source integration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-open-source.html)), Google Cloud ([Iceberg REST catalog with credential vending](https://cloud.google.com/bigquery/docs/blms-rest-catalog)), Cloudflare ([R2 Data Catalog](https://developers.cloudflare.com/r2/data-catalog/)), Snowflake ([Open Catalog](https://docs.snowflake.com/en/user-guide/opencatalog/overview), built on [Apache Polaris](https://github.com/apache/polaris)) and Databricks ([Iceberg access](https://docs.databricks.com/aws/en/external-access/iceberg), [credential vending](https://docs.databricks.com/aws/en/external-access/credential-vending)) all serve it. Open-source catalogs include [Lakekeeper](https://github.com/lakekeeper/lakekeeper) and [Apache Gravitino](https://github.com/apache/gravitino). AWS Lake Formation also [vends credentials](https://docs.aws.amazon.com/lake-formation/latest/dg/using-cred-vending.html) to engines. Delta Lake is moving the same way: its accepted [catalog-managed tables RFC](https://github.com/delta-io/delta/blob/master/protocol_rfcs/accepted/catalog-managed.md) makes the catalog, not the file system, decide whether a commit succeeded. Catalogs now govern AI assets too. Unity Catalog stores functions that agents call as tools from LangChain, OpenAI, Anthropic and other frameworks ([Unity Catalog AI](https://github.com/unitycatalog/unitycatalog/blob/main/docs/ai/usage.md)). The hard parts are correct optimistic concurrency when many writers commit to one table; credentials that are scoped to the minimum and rotate safely; and real conformance to a spec that each catalog implements a little differently.

**What students learn (technical)**

- The Iceberg REST catalog protocol: namespaces, tables, staged creates, commits with requirements such as `assert-ref-snapshot-id`, and `409 CommitFailedException` ([OpenAPI spec](https://github.com/apache/iceberg/blob/main/open-api/rest-catalog-open-api.yaml), [REST protocol notes](https://github.com/apache/iceberg/blob/main/docs/docs/rest-protocol.md))
- Optimistic concurrency for table metadata: compare-and-swap on the current metadata pointer, retries and conflict detection ([Iceberg spec](https://iceberg.apache.org/spec/))
- Catalog-managed commits for Delta tables, where the catalog is the source of truth for the latest version ([RFC](https://github.com/delta-io/delta/blob/master/protocol_rfcs/accepted/catalog-managed.md))
- Credential vending: the `X-Iceberg-Access-Delegation: vended-credentials` header, per-table temporary credentials, the table credentials endpoint, and rotating the server's encryption key
- Access control in a hierarchy of metastore, catalog, schema and table: privileges, ownership and inheritance ([users and privileges](https://github.com/unitycatalog/unitycatalog/blob/main/docs/server/users-privileges.md))
- Conformance testing against a spec, and finding concurrency anomalies from operation histories ([Elle](https://github.com/jepsen-io/elle))
- Measuring catalog latency and throughput as percentiles under mixed read and commit load

**Track A: open source (Unity Catalog)**

- *Work area, not a fixed issue list.* Unity Catalog is growing. Issues and pull requests not written by bots went from 220 (May–Jul 2026) to 346 (Aug–Oct). Pull requests went from 189 to 284 and issues from 31 to 62, with 238 more in November 1–21 alone. Items with "Iceberg" in the title went from 5 to 50, in line with the [roadmap](https://github.com/unitycatalog/unitycatalog/blob/main/roadmap.md) goal of full Iceberg REST catalog support. On 2026-11-21, 258 open issues had no assignee, and 220 of them had no linked open pull request. New issues arrived at 13 to 25 a month in Aug–Oct and 40 in November 1–21. In Aug–Oct, 85 pull requests from 18 authors without commit access were merged. Comment "take" on an issue to be assigned it, and sign off every commit under the DCO ([CONTRIBUTING](https://github.com/unitycatalog/unitycatalog/blob/main/CONTRIBUTING.md)). AI assistants are allowed, but you must understand and defend every line, and raw AI-generated pull requests are rejected ([AI policy](https://github.com/unitycatalog/unitycatalog/blob/main/AI_POLICY.md)). The issues below are examples: pick and claim yours in week 1, and post a short design on feature issues before writing code.
- *Example open, unassigned issues (2026-11-21):* [#1850 the Iceberg REST catalog does not serve registerTable](https://github.com/unitycatalog/unitycatalog/issues/1850) · [#2024 reuse table credential authorization for Iceberg reads after migration](https://github.com/unitycatalog/unitycatalog/issues/2024) · [#2276 rotate the credential encryption key without losing stored secrets](https://github.com/unitycatalog/unitycatalog/issues/2276) · [#2195 Delta REST create stores client-sent synthetic properties](https://github.com/unitycatalog/unitycatalog/issues/2195) · [#1576 credential check overhead on S3 external tables](https://github.com/unitycatalog/unitycatalog/issues/1576)
- *Alternate:* Apache Polaris implements the same Iceberg REST API, but its activity is falling (880 issues and pull requests in May–Jul 2026, 722 in Aug–Oct). Use it as a comparison target in Track B rather than as a second home for Track A.
- *Work:* take two or three issues to merged pull requests with tests. Iceberg REST changes should pass the Iceberg [REST Compatibility Kit](https://github.com/apache/iceberg/blob/main/open-api/README.md) tests that apply to them. Credential and authorization changes need tests for the denied case as well as the allowed one. For #1576, measure request latency before and after. Read [AGENTS.md](https://github.com/unitycatalog/unitycatalog/blob/main/AGENTS.md) for how to build and test the server.
- *Deliverables:* merged fixes with tests; a short note on what each change does to conformance or latency.

**Track B: self-contained**

- Build a conformance and concurrency test suite for the Iceberg REST catalog spec. Run it against at least three catalogs in Docker: Unity Catalog, Apache Polaris and Lakekeeper (or the Iceberg reference REST server). Start from the Iceberg REST Compatibility Kit and record which tests each catalog passes, fails or skips.
- Add tests the kit does not cover:
  - concurrent creates of the same table name (compare [#1837](https://github.com/unitycatalog/unitycatalog/issues/1837));
  - N writers committing to one table with stale `assert-ref-snapshot-id` requirements;
  - rename during commit;
  - drop during read;
  - for vended credentials, whether they are scoped to the requested table and expire.
- Record every operation and its result as a history, and check it for lost updates and duplicate tables with Elle or your own checker. Report conflict rate, retry count and p50/p95/p99 commit latency as writers increase from 1 to 64.
- *Deliverables:* the suite with a one-command Docker setup; a conformance matrix per catalog; a concurrency report with any anomalies found, filed upstream as reproducible issues.

**Timeline**

1. Weeks 1–2: run Unity Catalog from the [quickstart](https://github.com/unitycatalog/unitycatalog/blob/main/docs/quickstart.md). Create and commit an Iceberg table through its [Iceberg REST API](https://github.com/unitycatalog/unitycatalog/blob/main/docs/usage/api/iceberg.md) from Spark or PyIceberg, then read the request path in [IcebergRestCatalogService](https://github.com/unitycatalog/unitycatalog/blob/main/server/src/main/java/io/unitycatalog/server/service/IcebergRestCatalogService.java). Claim issues (Track A) or bring up the three catalogs and run the compatibility kit (Track B).
2. Weeks 3–5: reproduce the chosen issues and post designs (Track A), or build the test harness and history recorder (Track B).
3. Weeks 6–9: fix the issues with tests (Track A), or add the concurrency, rename, drop and credential-scope tests (Track B).
4. Weeks 10–11: measure conformance, conflict rate and commit latency under load.
5. Week 12: write up.

**Industry benchmark.** No standard benchmark exists for catalogs, so combine three. The Iceberg [REST Compatibility Kit](https://github.com/apache/iceberg/blob/main/open-api/README.md) is the spec's conformance suite and runs against any REST server. The [Polaris benchmarks](https://github.com/apache/polaris-tools/blob/main/benchmarks/README.md) are Gatling workloads for reads, updates and table commits, including a weighted workload where clients conflict, and they work against any Iceberg REST catalog. [LST-Bench](https://github.com/microsoft/lst-bench) (SIGMOD 2024) runs [TPC-DS](https://www.tpc.org/tpcds/)-based sessions, including concurrent ones, over Delta and Iceberg tables. Use it for end-to-end effects through a catalog. Report percentiles, not averages.

**Team.** One student owns the Docker setup, catalogs and engines, one the fixes or the test suite, and one load generation, measurement and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8575248002), [Snowflake](https://jobs.ashbyhq.com/snowflake/67057ad9-3f52-4f54-80c6-20a1ea026db4), [Starburst](https://job-boards.greenhouse.io/starburst/jobs/5434578008)
- *India:* [Databricks (Bengaluru)](https://databricks.com/company/careers/open-positions/job?gh_jid=7647294002), [ClickHouse](https://jobs.ashbyhq.com/clickhouse/f0495f4d-fcc2-4a55-b9d5-5e7dbf20df1d), [Starburst](https://job-boards.greenhouse.io/starburst/jobs/5416975008)
- *Indian startups in this area:* [Atlan](https://inc42.com/buzz/atlan-raises-105-mn-to-strengthen-data-and-ai-governance-products/), [e6data](https://entrackr.com/2024/09/e6data-raises-10-mn-in-series-a-round-led-by-accel)
- *Job listings, November 2026:* Databricks: US 3,265, India 6,375; Spark: US 3,136, India up to 19,849 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: open table formats 0.3% → 0.6% and Java/Scala 3.8% → 4.2% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for data-platform, catalog and governance, and lakehouse-infrastructure roles. Barrier: moderate (Java services, REST protocols and cloud identity).
