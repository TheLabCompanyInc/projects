# Arrow Python UDF performance in Spark: serialization, vectorized UDFs and per-call profiling

**12 weeks · laptop.** Most Spark users write Python, and much of their custom logic runs as Python user-defined functions (UDFs). Spark's engine runs on the JVM, so every UDF call ships rows to a separate Python worker process and ships results back. With Apache Arrow, data crosses that boundary as columnar batches rather than pickled rows, and pandas and Arrow UDFs then work on whole batches at once. The cost now sits in batch conversion, type coercion, worker threads and the protocol between the JVM and Python, and wrong results there are silent. Work on Spark's Arrow and Python UDF path, and measure throughput and per-call overhead before and after. Two tracks: an open-source track in Apache Spark and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python and pandas, reading Scala or Java, data structures and memory layout (arrays, buffers, null bitmaps), processes and sockets, basic profiling.

**Why it is worth solving.** Engines across the industry move data to Python in batches because row-at-a-time calls are slow. Spark's [Arrow Python UDFs](https://spark.apache.org/docs/latest/api/python/tutorial/sql/arrow_pandas.html) (`useArrow=True` or `spark.sql.execution.pythonUDF.arrow.enabled`) replace cloudpickle row serialization, which "encounter[s] performance bottlenecks, particularly when dealing with large data inputs and outputs" ([Databricks](https://www.databricks.com/blog/arrow-optimized-python-udfs-apache-sparktm-35)). [Snowflake vectorized Python UDFs](https://docs.snowflake.com/en/developer-guide/udf/python/udf-python-batch) receive "batches of input rows as Pandas DataFrames". [BigQuery](https://cloud.google.com/bigquery/docs/user-defined-functions-python) supports vectorized Python UDFs. [Ray Data](https://docs.ray.io/en/latest/data/batch_inference.html) runs batch inference through `map_batches`. The same path carries AI workloads: Spark's [`predict_batch_udf`](https://spark.apache.org/docs/latest/api/python/reference/api/pyspark.ml.functions.predict_batch_udf.html) runs model inference over Arrow batches inside pandas UDFs. Spark is still changing this code quickly:
- Pipelined JVM-to-Python transfer ([SPARK-56642](https://issues.apache.org/jira/browse/SPARK-56642))
- No more per-row argument tuples ([SPARK-60599](https://issues.apache.org/jira/browse/SPARK-60599))
- A new handler per UDF eval type ([SPARK-60503](https://issues.apache.org/jira/browse/SPARK-60503))
- In-process execution through the Arrow C Data Interface ([SPARK-59718](https://issues.apache.org/jira/browse/SPARK-59718)), added and then reverted on master in November 2026

The hard parts:
- Keeping results identical to SQL and to pickled UDFs across types (nulls, 64-bit integers, decimals, timestamps)
- Hiding transfer cost behind compute
- Finding where each microsecond of a call goes

**What students learn (technical)**

- The Arrow columnar format: buffers, validity bitmaps, record batches and the IPC stream ([format spec](https://arrow.apache.org/docs/format/Columnar.html)); zero-copy sharing across languages ([C Data Interface](https://arrow.apache.org/docs/format/CDataInterface.html))
- How Spark runs Python: the physical operator ([ArrowEvalPythonExec](https://github.com/apache/spark/blob/master/sql/core/src/main/scala/org/apache/spark/sql/execution/python/ArrowEvalPythonExec.scala)), the worker protocol ([worker.py](https://github.com/apache/spark/blob/master/python/pyspark/worker.py)) and the batch serializers ([serializers.py](https://github.com/apache/spark/blob/master/python/pyspark/sql/pandas/serializers.py))
- Type mapping and coercion between Spark SQL, Arrow and pandas, and where precision is lost (nullable int64 cast to float64, decimal rounding, timestamp ranges and time zones)
- UDF kinds and their execution models: scalar, grouped-map, cogrouped, grouped-aggregate, `mapInArrow` and Python UDTFs ([UDTF guide](https://spark.apache.org/docs/latest/api/python/tutorial/sql/python_udtf.html))
- Overlapping transfer with compute: batch size, pipelining and thread pools inside the Python worker
- Profiling across a process boundary: Spark's UDF profilers (`spark.sql.pyspark.udf.profiler`, [debugging guide](https://spark.apache.org/docs/latest/api/python/development/debugging.html)) and sampling profilers such as [py-spy](https://github.com/benfred/py-spy)
- Microbenchmarking with [ASV](https://asv.readthedocs.io/) and reporting variance, not single runs

**Track A: open source (Apache Spark)**

- *Work area, not a fixed issue list.* The Arrow and Python UDF area of Spark is growing. Spark tracks it in JIRA with component PySpark and summaries that mention Arrow, UDFs, UDTFs, toPandas, mapInPandas or mapInArrow. Tickets created went from 52 (May–Jul 2026) to 65 (Aug–Oct), with 31 in October alone and 16 more in November 1–21. New tickets arrive at 15–31 a month. On 2026-11-21, 94 open tickets had no assignee and 78 of them had no linked open pull request. In Aug–Oct, 49 tickets were fixed. 8 of those fixes came from 6 contributors outside the committer list, while one committer handled 30, so reviewers are active in this area. Contribution rules ([contributing guide](https://spark.apache.org/contributing.html)):
  - No ICLA: opening a pull request licenses the work under the Apache License.
  - Committers set the JIRA assignee when they merge, so comment on the ticket that you have started.
  - Performance PRs must include a benchmark.
  - The PR template asks whether generative AI was used and wants a `Generated-by:` line if so ([ASF guidance](https://www.apache.org/legal/generative-tooling.html)).
  The tickets below are examples: pick and announce yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [SPARK-55012 reuse one thread pool and chunk work in concurrent Arrow UDF execution](https://issues.apache.org/jira/browse/SPARK-55012) · [SPARK-52794 remove a needless conversion in Arrow-optimized Python UDTFs](https://issues.apache.org/jira/browse/SPARK-52794) · [SPARK-56999 coerce mapInArrow output batches to the declared schema](https://issues.apache.org/jira/browse/SPARK-56999) · [SPARK-61947 a NULL grouping key corrupts state for other keys in the same Arrow batch](https://issues.apache.org/jira/browse/SPARK-61947) · [SPARK-54891 unify type coercion for Arrow-backed Python UDFs](https://issues.apache.org/jira/browse/SPARK-54891)
- *Work:* take two or three tickets to merged pull requests.
  - Four of the five examples had a pull request that was closed without merging. Read it and the review comments first, and say on the ticket that you are picking it up.
  - Bug fixes need a test that fails before the fix.
  - Performance changes need before-and-after results from Spark's [Python benchmark suite](https://github.com/apache/spark/tree/master/python/benchmarks), using `./python/asv continuous`.
  - SPARK-54891 changes user-visible behaviour, so agree on a design on the ticket or the dev list before coding.
- *Deliverables:* merged fixes with tests; ASV before-and-after results.

**Track B: self-contained**

- Build a UDF microbenchmark on a local PySpark build. Cover pickled UDFs, Arrow UDFs, scalar pandas UDFs, grouped-map, `mapInArrow` and an Arrow UDTF. Sweep row count, column count, column width (ints, strings, nested structs) and Arrow batch size (`spark.sql.execution.arrow.maxRecordsPerBatch`).
- Build a per-call profiler. It should split each batch's time into:
  - JVM-side Arrow writing
  - Socket transfer
  - Arrow-to-pandas conversion
  - The user function
  - Result conversion and coercion
  - JVM-side reading

  Use timestamps on both sides of the worker protocol plus py-spy samples, and check the totals against wall-clock time and Spark's built-in profiler.
- Add a correctness checker: run the same function as a SQL expression, a pickled UDF and an Arrow UDF over edge-case data (nulls next to large int64 values, decimals, out-of-range timestamps, NaN), and report every difference.
- *Deliverables:* the benchmark, profiler and checker with tests; a report showing where time goes for each UDF kind and data shape, and a list of any result differences found (file real ones as JIRA tickets).

**Timeline**

1. Weeks 1–2: build Spark from source ([building Spark](https://spark.apache.org/docs/latest/building-spark.html), [developer tools](https://spark.apache.org/developer-tools.html)), run the PySpark tests for one UDF kind and `./python/asv run --python=same --quick`; pick tickets (Track A) or write the first benchmark cases (Track B).
2. Weeks 3–5: reproduce the chosen tickets and read the earlier closed pull requests (Track A), or build the benchmark sweep (Track B).
3. Weeks 6–9: fix with tests and get review (Track A), or build the profiler and the correctness checker (Track B).
4. Weeks 10–11: run ASV and TPC-DS before and after; profile the UDF-heavy queries.
5. Week 12: write up.

**Industry benchmark.** No industry-standard benchmark exists for Python UDFs, so use two layers:
- Spark's own [ASV suite](https://github.com/apache/spark/tree/master/python/benchmarks) for UDF microbenchmarks. It includes [pipelined UDF](https://github.com/apache/spark/blob/master/python/benchmarks/bench_pipelined_udf.py) and [per-eval-type worker](https://github.com/apache/spark/blob/master/python/benchmarks/bench_eval_type.py) benchmarks, and committers expect its numbers in performance PRs.
- [TPC-DS](https://www.tpc.org/tpcds/), the standard decision-support benchmark that vendors and query engines use, run through Spark's [TPCDSQueryBenchmark](https://github.com/apache/spark/blob/master/sql/core/src/test/scala/org/apache/spark/sql/execution/benchmark/TPCDSQueryBenchmark.scala). Use it to show that JVM-side changes don't slow SQL queries. Add a variant in which a few queries call the same logic as Python UDFs, to measure end-to-end overhead.

Report medians and spread over repeated runs, not single runs.

**Team.** One student owns the Spark build, test setup and benchmark runs, one the fixes or the profiler, and one type correctness and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8663972002), [Anyscale](https://jobs.ashbyhq.com/anyscale/01aef589-e268-4b22-b513-d1f9f076210f), [Eventual](https://jobs.ashbyhq.com/eventual/cfd54310-5693-4efc-8b17-abb1b905a269)
- *India:* [Databricks Bengaluru](https://databricks.com/company/careers/open-positions/job?gh_jid=8829029002), [Anyscale](https://jobs.ashbyhq.com/anyscale/2d76cfa2-f857-42b2-9c74-c07beca01458)
- *Indian startups in this area:* [e6data](https://www.entrepreneur.com/en-in/news-and-trends/accel-and-beenext-back-data-intelligence-platform-e6data/480021)
- *Job listings, November 2026:* Spark: US 3,136, India up to 19,849; Databricks: US 3,265, India 6,375 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: Java/Scala 3.8% → 4.2% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for query-engine, data-platform and ML data-pipeline roles (Spark, Ray Data, Daft). Barrier: moderate (Python and pandas, reading the Scala side, Arrow internals).
