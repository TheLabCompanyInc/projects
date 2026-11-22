# Safe database access for AI agents: MCP database tools and text-to-SQL

**12 weeks · laptop with Docker plus LLM API credits.** Many AI agents answer questions by querying databases. They do this through tools served over the Model Context Protocol (MCP), or by writing SQL directly from a question in plain English (text-to-SQL). The agent must find the right tables in a large schema and write SQL that returns the right answer. It must never change data it was only meant to read, and it must not run a query that scans a whole warehouse. Work on the database tools that agents call, and measure query correctness, safety and cost. Two tracks: an open-source track in MCP Toolbox for Databases and a self-contained track that needs no upstream merge.

**Difficulty: Beginner to intermediate**

**Skills to start:** Go (Track A) or Python (Track B), SQL, PostgreSQL or SQLite basics, Docker.

**Why it is worth solving.** Data platforms let users ask questions in natural language and answer them from their own databases. Snowflake's [Cortex Analyst](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst) generates SQL from questions in natural language, and Databricks' [Genie](https://docs.databricks.com/aws/en/genie/) answers data questions asked in natural language. Open MCP servers give coding agents and production agents the same access: [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox), [Supabase MCP](https://github.com/supabase-community/supabase-mcp) and [Postgres MCP Pro](https://github.com/crystaldba/postgres-mcp). Safety is the hard part. The reference Postgres MCP server ran each query in a read-only transaction, but a query containing `COMMIT;` ended that transaction and could drop every table ([Datadog Security Labs](https://securitylabs.datadoghq.com/articles/mcp-vulnerability-case-study-SQL-injection-in-the-postgresql-mcp-server/)). A prompt injected into a support ticket made an agent with full database access copy secret tokens into a reply ([analysis](https://simonwillison.net/2025/Jul/6/supabase-mcp-lethal-trifecta/)). The recommended fix was a read-only, project-scoped mode. OWASP lists this class of risk as [excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/). Correctness is not solved either: on the [BIRD](https://bird-bench.github.io) test set, the best system answers 83.4% of questions correctly, against 93.0% for data engineers and database students.

**What students learn (technical)**

- How agents reach databases through MCP: tools, input schemas, and tool annotations such as `readOnlyHint` ([MCP schema](https://modelcontextprotocol.io/specification/2025-11-25/schema))
- Schema linking: choosing the relevant tables and columns from a large schema, and grounding generated SQL in column descriptions and sample values ([BIRD paper](https://arxiv.org/abs/2305.03111))
- Read-only enforcement in layers: database roles and grants ([CREATE ROLE](https://www.postgresql.org/docs/current/sql-createrole.html)), read-only transactions ([SET TRANSACTION](https://www.postgresql.org/docs/current/sql-set-transaction.html)), single-statement prepared statements ([PREPARE](https://www.postgresql.org/docs/current/sql-prepare.html)), statement allowlists built from a SQL parser ([sqlglot](https://github.com/tobymao/sqlglot)), and SQLite's [authorizer](https://www.sqlite.org/c3ref/set_authorizer.html)
- SQL injection through templated queries, multi-statement strings, and prompt injection that arrives in query results
- Query cost control: `EXPLAIN` cost estimates ([EXPLAIN](https://www.postgresql.org/docs/current/sql-explain.html)), statement timeouts ([client settings](https://www.postgresql.org/docs/current/runtime-config-client.html)), row limits and pagination
- Measuring text-to-SQL correctness: execution accuracy, test-suite accuracy ([paper](https://arxiv.org/abs/2010.02840)), and efficiency scores

**Track A: open source (MCP Toolbox for Databases)**

- *Work area, not a fixed issue list.* Toolbox serves MCP tools for 49 database source types, and work on its SQL databases is growing. The repository as a whole is steady: 471 issues and pull requests not written by bots in May–Jul 2026 and 468 in Aug–Oct. Items whose title names a SQL database (Postgres, AlloyDB, Cloud SQL, MySQL, Spanner, SQL Server, Oracle, Snowflake and others) doubled from 56 to 111, and issues alone grew from 15 to 28. About 30 new issues are opened each month (46 in October). On 2026-11-21, 37 open issues had no assignee and no linked open pull request.
- *Who reviews.* Google maintainers review and merge outside work: about 20 authors from outside Google had pull requests merged in Aug–Oct.
- *Contribution rules.* Outside pull requests are accepted under the [Google CLA](https://cla.developers.google.com/), a one-time agreement each contributor signs. Maintainers assign most new issues to a team member at triage, and they assign an issue to an outside contributor who asks for it. The issues below are examples; re-pick and ask to be assigned in week 1.
- *Example open, unassigned issues (2026-11-21):* [#900 rename template parameters to signal SQL-injection risk](https://github.com/googleapis/mcp-toolbox/issues/900) · [#1527 scope a Postgres source to specific tables](https://github.com/googleapis/mcp-toolbox/issues/1527) · [#2297 pagination so the agent knows more rows exist](https://github.com/googleapis/mcp-toolbox/issues/2297) · [#2317 hide tools the user's database privileges do not allow](https://github.com/googleapis/mcp-toolbox/issues/2317) · [#1171 handle results too large for the model's context](https://github.com/googleapis/mcp-toolbox/issues/1171)
- *Work:* run Toolbox against local Postgres and SQLite with the [prebuilt tools](https://mcp-toolbox.dev/documentation/configuration/prebuilt-configs/). Write attack tests against [postgres-execute-sql](https://mcp-toolbox.dev/integrations/postgres/tools/postgres-execute-sql/) and [postgres-sql](https://mcp-toolbox.dev/integrations/postgres/tools/postgres-sql/): multi-statement strings, writes from a read-only tool, template-parameter injection, and unbounded scans. Then land two or three changes with unit and integration tests, as [CONTRIBUTING](https://github.com/googleapis/mcp-toolbox/blob/main/CONTRIBUTING.md) requires. For non-trivial changes, agree a design on the issue first.
- *Deliverables:* merged changes with tests; the attack tests and their results before and after.

**Track B: self-contained**

- Build a text-to-SQL agent in Python that answers questions over SQLite and PostgreSQL through a small MCP server. The server exposes schema-listing tools and one query tool.
- Add schema linking: retrieve relevant tables and columns with their descriptions and sample values before generating SQL, then repair queries that fail to execute.
- Enforce read-only access in layers: a read-only database role, read-only transactions, one statement per call, a parser-based allowlist of statements, `EXPLAIN` cost limits, timeouts and row caps. Measure what each layer stops, using an attack suite of unsafe questions and injected instructions in table data.
- Evaluate on [BIRD Mini-Dev](https://github.com/bird-bench/mini_dev) (500 tasks on SQLite, MySQL and PostgreSQL) and the 135 SQLite tasks of Spider 2.0-Lite.
- *Deliverables:* the agent and server with tests; a report on execution accuracy, efficiency, tokens per question, unsafe statements blocked and safe queries wrongly blocked, for each guardrail configuration.

**Timeline**

1. Weeks 1–2: run Toolbox with Postgres and an MCP client. Read the [developer guide](https://github.com/googleapis/mcp-toolbox/blob/main/DEVELOPER.md), ask to be assigned issues and land one small fix (Track A), or load BIRD Mini-Dev into SQLite and Postgres and score a baseline prompt that writes SQL directly (Track B).
2. Weeks 3–5: write attack tests and agree designs on the chosen issues (Track A), or build the MCP server, the agent loop and schema linking (Track B).
3. Weeks 6–9: fix the chosen issues with tests (Track A), or add the read-only layers, cost limits and the attack suite (Track B).
4. Weeks 10–11: re-run the attack tests on the merged changes (Track A), or measure correctness, safety and cost for each guardrail configuration (Track B).
5. Week 12: write up.

**Industry benchmark.** [BIRD](https://bird-bench.github.io): 12,751 question–SQL pairs over 95 databases (33.4 GB). It scores execution accuracy (EX) and an efficiency score (R-VES); the best system reaches 83.4% EX on the test set. [Spider 2.0](https://github.com/xlang-ai/Spider2) ([paper](https://arxiv.org/abs/2411.07763)) covers real-world enterprise workflows. Its Lite setting has 547 tasks across BigQuery, Snowflake and SQLite. Use BIRD Mini-Dev and the Spider 2.0-Lite SQLite tasks, report execution accuracy alongside the rate of unsafe statements blocked, and use [test-suite accuracy](https://github.com/taoyds/test-suite-sql-eval) to catch queries that are right only by chance.

**Team.** One student owns the database setup and attack tests, one the fixes or the agent, and one evaluation and cost measurement. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Snowflake](https://jobs.ashbyhq.com/snowflake/c0b3a0bb-f3bd-4df2-863e-5abe846ba1c0), [Hex](https://jobs.ashbyhq.com/hex/f2562cd7-abf2-434b-85ff-0a5016fbf0d6), [ClickHouse](https://jobs.ashbyhq.com/clickhouse/863956bc-9a2e-4531-ba9e-45c409e4f1ca)
- *India:* [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8679982002), [MongoDB](https://www.mongodb.com/careers/job/?gh_jid=8127772)
- *Indian startups in this area:* [Atlan](https://jobs.ashbyhq.com/atlan/20fe5046-b287-40f6-990f-842ad75526e5), [Composio](https://jobs.ashbyhq.com/composio/a4046674-59ee-41fd-9045-2a7058a467e1)
- *Job listings, November 2026:* PostgreSQL: US 3,726, India 22,778 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: MCP 0.3% → 1.4% and Postgres 14.3% → 18.6% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for data-platform, AI-application and agent-tooling roles. Barrier: low (SQL, Docker, and Go or Python).
