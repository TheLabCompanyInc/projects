# Spark Connect client parity and observability: thin clients, plan diffs and RPC tracing

**12 weeks · laptop (Linux or macOS, 16 GB RAM, Java 17); no GPU or LLM API credits needed.** Spark Connect splits Apache Spark into a small client library and a server. The client turns DataFrame or SQL code into a plan, a description of the query that has not yet been checked against the real tables. It encodes the plan as protobuf and sends it over gRPC. The server checks the plan, optimizes and runs it, then streams the results back as Arrow batches. The application does not have to host Spark's coordinating process (the driver), so Spark can be used from an IDE, a notebook server or any application. It also means every client (Python, Scala, Go, Swift, Rust) has to behave exactly like classic Spark, and every problem has to be debugged across the network link between client and server. Work on Connect's parity gaps, error reporting and network round trips in Apache Spark, and measure behaviour and latency on TPC-H. Two tracks: an open-source track in Apache Spark and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python (Scala or Java reading ability helps), SQL and DataFrame basics, how a client talks to a server over RPC, Git and code review.

**Why it is worth solving.** Managed Spark services expose Spark to users through Connect. Databricks Connect, which is "built on open-source Spark Connect" ([docs](https://docs.databricks.com/aws/en/dev-tools/databricks-connect/)), lets users "connect any IDE, notebook server, or custom application to Databricks compute" ([IDE tools](https://docs.databricks.com/aws/en/dev-tools/ide-tools)). Amazon EMR Serverless lets local PySpark clients reach remote Spark through Connect ([docs](https://docs.aws.amazon.com/emr/latest/EMR-Serverless-UserGuide/spark-connect.md)). Google's Serverless for Apache Spark ships a wrapper around the Connect client ([docs](https://docs.cloud.google.com/dataproc-serverless/docs/guides/spark-connect-client)). Other engines implement the Connect protocol so that existing Spark code runs on them unchanged. Snowflake's [Snowpark Connect](https://docs.snowflake.com/en/developer-guide/snowpark-connect/snowpark-connect-overview) runs PySpark DataFrame code on a Snowflake warehouse. [Sail](https://github.com/lakehq/sail) is a Rust engine that speaks the same protocol. AI agents use the same path: the langchain-sail package "connects LangChain agents to Sail through Spark Connect" ([LakeSail docs](https://docs.lakesail.com/sail/main/guide/integrations/langchain.html)), so a parity or error-reporting bug reaches agents as well as people. The hard parts:

- **Analysis is deferred, so errors move.** Connect checks a plan only when it runs. A misspelled column raises no error until an action runs or the schema is accessed ([Databricks: Connect vs Classic](https://docs.databricks.com/aws/en/spark/connect-vs-classic)).
- **Clients drift from classic Spark.** Each client re-implements the DataFrame API on the client side, so its behaviour can differ from classic Spark.
- **Errors and latency are hidden behind gRPC.** Error details and per-statement round trips sit behind the RPC layer, where they are hard to see.

**What students learn (technical)**

- Client-server query execution: plans encoded as protobuf ([relations.proto](https://github.com/apache/spark/blob/master/sql/connect/common/src/main/protobuf/spark/connect/relations.proto)), server-side analysis, and Arrow result streaming ([Spark Connect overview](https://spark.apache.org/docs/latest/spark-connect-overview.html))
- The Connect RPC surface ([base.proto](https://github.com/apache/spark/blob/master/sql/connect/common/src/main/protobuf/spark/connect/base.proto)):
  - ExecutePlan and AnalyzePlan, which runs explain in its simple, extended, cost and formatted modes
  - reattachable execution with ReattachExecute and ReleaseExecute
  - FetchErrorDetails, Interrupt and session lifecycle
- Lazy versus eager analysis, and why it changes where and when errors appear
- API parity testing: Spark runs one test body against both classic Spark and Connect (the 40 `test_parity_*` suites in [pyspark/sql/tests/connect](https://github.com/apache/spark/tree/master/python/pyspark/sql/tests/connect))
- gRPC interceptors and proxies: server interceptors (Spark's `spark.connect.grpc.interceptor.classes`), metadata and size limits ([gRPC interceptors](https://grpc.io/docs/guides/interceptors/), [Envoy gRPC](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_protocols/grpc))
- Logical and physical plan comparison: normalizing expression IDs and comparing optimized plans ([EXPLAIN](https://spark.apache.org/docs/latest/sql-ref-syntax-qry-explain.html))
- Measuring RPC count, bytes and latency percentiles per query

**Track A: open source (Apache Spark)**

- *Work area, not a fixed issue list.* Spark Connect is growing. Tickets in the Spark JIRA component "Connect" went from 182 (May–Jul 2026) to 336 (Aug–Oct), and new tickets per month rose from 48 in May to 129 in October. Issue supply: on 2026-11-21, 344 open Connect tickets had no assignee, and 306 of them were not named in any open apache/spark pull request.
- *Who reviews.* Spark committers review and merge Connect work. Of the 289 Connect tickets fixed in Aug–Oct, 29 were fixed by 20 contributors who are not Spark committers.
- *Contribution rules.* Spark does not need an ICLA: opening a pull request licenses the work under the project's license ([contributing guide](https://spark.apache.org/contributing.html)). You do not need to be the JIRA assignee to work on a ticket, because committers set the assignee when they merge. Instead, comment on the ticket that you have started, and check for linked pull requests first. Request a JIRA account through the [ASF self-serve portal](https://selfserve.apache.org/jira-account.html). Pull requests must say whether generative AI tools were used, with a `Generated-by:` line ([ASF generative tooling guidance](https://www.apache.org/legal/generative-tooling.html)). Design questions go on the JIRA ticket before code.
- *Example open, unassigned issues (2026-11-21):* [SPARK-62068 support SparkSession.getOrCreateDataFrame in Spark Connect](https://issues.apache.org/jira/browse/SPARK-62068) · [SPARK-57275 the Python client rejects valid Arrow results that hold several record batches](https://issues.apache.org/jira/browse/SPARK-57275) · [SPARK-59724 coalesce per-response ReleaseExecute RPCs to cut round trips](https://issues.apache.org/jira/browse/SPARK-59724) · [SPARK-52571 "Deadline Exceeded" reported when the real cause is a size limit](https://issues.apache.org/jira/browse/SPARK-52571) · [SPARK-55931 expose the error class when error metadata is too large, for proxies and monitoring](https://issues.apache.org/jira/browse/SPARK-55931)
- *Work:* take two or three tickets to merged pull requests. Parity fixes need a test in the shared parity suites that passes on both classic Spark and Connect. Error-reporting fixes need a test that triggers the failure. Performance changes such as SPARK-59724 need RPC counts and latency before and after, with the network delay between client and server named in the report. SPARK-62068 adds an RPC or command, so post a design on the ticket and agree it before writing code.
- *Deliverables:* merged fixes with tests; before-and-after RPC or latency measurements.

**Track B: self-contained**

- **Build a recording proxy.** Write a gRPC proxy in Python or Go that sits between a Spark Connect client and server. For every ExecutePlan, AnalyzePlan and ReleaseExecute call it records:
  - the request protobuf
  - response sizes and timing
  - any error metadata
- **Diff each plan against classic Spark.** Replay every recorded plan through AnalyzePlan in extended explain mode. Run the same query in classic PySpark and capture its explain output. Normalize expression IDs and compare the optimized logical plans and the physical plans. Also compare the result rows and the error messages.
- **Run it on TPC-H at scale factor 1.** Run all 22 TPC-H queries as SQL, using the copies in Spark's test suite. Also run five of them (Q1, Q3, Q5, Q6, Q10) as DataFrame code, ported to PySpark from the Scala DataFrame versions in [ssavvides/tpch-spark](https://github.com/ssavvides/tpch-spark). Report:
  - plan differences
  - result mismatches
  - RPCs per query, broken down by type
  - Connect against classic latency at p50, p95 and p99
  - the latency the proxy itself adds
- **Measure network delay.** Add an artificial delay between proxy and server and show how per-statement round trips grow (the issue behind SPARK-59724).
- *Deliverables:* the proxy and diff tool with tests; a report on plan parity, RPC counts and latency for the 22 queries.
- *Stretch goals:* scale factor 10; DataFrame versions of all 22 queries.

**Timeline**

1. Weeks 1–2: build Spark from source ([developer tools](https://spark.apache.org/developer-tools.html)), start a Connect server, connect from PySpark, run one parity test suite, then pick tickets and comment on them (Track A). Install the client with `pip install pyspark[connect]`, start a Connect server from a [Spark binary download](https://spark.apache.org/downloads.html) ([Connect quickstart](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_connect.html)), generate TPC-H data and run the queries on classic Spark and on Connect (Track B).
2. Weeks 3–5: reproduce the chosen tickets and post designs (Track A), or build the proxy and record plans and RPCs (Track B).
3. Weeks 6–9: fix the tickets with parity or error-path tests (Track A), or build the plan normalizer, the plan and result diff, the DataFrame ports and the network-delay tests (Track B).
4. Weeks 10–11: measure RPC counts and latency before and after the fixes (Track A), or on TPC-H at scale factor 1 (Track B).
5. Week 12: write up.

**Industry benchmark.** [TPC-H](https://www.tpc.org/tpch/) has 22 decision-support queries over a generated schema, run at fixed scale factors ([specification](https://www.tpc.org/tpc_documents_current_versions/pdf/tpc-h_v3.0.1.pdf)). Spark keeps all 22 queries in its own test suite ([tpch queries](https://github.com/apache/spark/tree/master/sql/core/src/test/resources/tpch), [TPCHQuerySuite](https://github.com/apache/spark/blob/master/sql/core/src/test/scala/org/apache/spark/sql/TPCHQuerySuite.scala)). DuckDB's [tpch extension](https://duckdb.org/docs/stable/core_extensions/tpch) and [databricks/tpch-dbgen](https://github.com/databricks/tpch-dbgen) generate the data. Sail publishes [derived TPC-H results](https://docs.lakesail.com/sail/latest/introduction/benchmark-results/) at scale factor 100 against Spark, using the Connect protocol. Label your results as "derived", since they are not audited TPC results, and report percentiles, not averages.

**Team.** One student owns the Spark setup, TPC-H data and benchmark runs. One owns the fixes or the proxy. One owns parity testing, plan diffing and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Snowflake](https://jobs.ashbyhq.com/snowflake/57131f28-cdf8-4776-aa87-8f9339e494ab), [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8663972002)
- *India:* [Databricks Bengaluru](https://databricks.com/company/careers/open-positions/job?gh_jid=8795446002), [Fivetran](https://www.fivetran.com/careers/job?gh_jid=7818250003), [Tekion](https://jobs.ashbyhq.com/Tekion/c8419058-4c03-459f-a100-6206025aae6b)
- *Indian startups in this area:* [e6data](https://www.entrepreneur.com/en-in/news-and-trends/accel-and-beenext-back-data-intelligence-platform-e6data/480021), [Acceldata](https://www.entrepreneur.com/en-in/finance/acceldata-raises-35-mn-in-series-b-round/388316)
- *Job listings, November 2026:* Spark: US 3,136, India up to 19,849; Databricks: US 3,265, India 6,375 (US from Dice, India from Naukri; "up to" marks an upper bound, because Naukri's search for a multi-word term also counts postings that contain the words separately)
- *Hiring trend, past year:* US: Java/Scala 3.8% → 4.2% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for Spark runtime, query-engine compatibility, data-platform and developer-tooling roles. Barrier: medium (Python first; Scala, gRPC and the Spark planner are learned during the project).
