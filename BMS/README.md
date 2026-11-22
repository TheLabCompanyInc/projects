# BMS project set

As of 2026-11-21

Ten software projects for teams of three students, each 12 weeks. Five are chosen for strong hiring demand today and five for fast-rising skills, two of them in ML compilers. Eight are beginner or intermediate and two are advanced. Nine run on a laptop; project 10 needs a GPU with 16 GB or more, or a cloud GPU. Each guide has two tracks: an open-source track that lands fixes in a growing project, and a self-contained track that needs no upstream merge. Each is measured against an industry benchmark and lists companies hiring in the US and India. A PDF of each guide sits next to it.

## How the set was chosen

- **Strong hiring now (1–5):** skills with large current job counts in both countries: Kubernetes (US 10,104, India 22,948), Spark and Databricks (Databricks has open Bengaluru roles, linked in the guides), LLM applications (India 22,402), and Postgres (US 3,726, India 22,778, and rising on Hacker News from 14.3% to 18.6% of "Who is hiring" posts).
- **Strong future trend (6–10):** skills rising fastest in hiring posts: AI agents (10.6% → 20.3% of Hacker News "Who is hiring" posts), MCP (0.3% → 1.4%), LLM inference (1.5% → 2.6%) and CUDA and GPU (1.8% → 2.7%). Projects 6 and 7 are ML-compiler projects: compiler roles are flat on Hacker News, but inference-chip companies had 24 open compiler and kernel roles on 2026-11-21, 16 posted since May 21, and PyTorch's compiler and Triton sit inside LLM serving.
- **Every project has an AI angle**, and every open-source track was checked on 2026-11-21 for growth, outside contributors getting merged, and a supply of open, unassigned issues.

## Projects

| # | Project | Skills to start | Difficulty | Hardware | Why | Paper |
|---|---|---|---|---|---|---|
| 1 | [Kubernetes API server storage: watch cache and consistent reads](01-apiserver-storage.md) | Go, Linux, replication and consistency basics | Intermediate | laptop | Strong hiring now | — |
| 2 | [Spark Connect client parity and observability: thin clients, plan diffs and RPC tracing](02-spark-connect-parity.md) | Python, SQL and DataFrames, RPC basics | Intermediate | laptop | Strong hiring now | — |
| 3 | [Parsing documents for RAG: layout, tables and OCR with Docling](03-document-parsing-rag.md) | Python, basic machine learning, RAG basics | Intermediate | laptop plus LLM API credits | Strong hiring now | — |
| 4 | [Safe database access for AI agents: MCP database tools and text-to-SQL](04-mcp-database-tools.md) | Go or Python, SQL, PostgreSQL or SQLite, Docker | Beginner to intermediate | laptop with Docker plus LLM API credits | Strong hiring now | — |
| 5 | [Serverless Postgres with separated storage and compute: WAL durability, page servers and branching](05-serverless-postgres-storage.md) | C, Rust, Go or Python; Postgres; operating systems; replication | Advanced | laptop | Strong hiring now | — |
| 6 | [Finding and fixing lowering bugs in the Triton compiler](06-triton-compiler.md) | Python, C++, how a compiler works | Intermediate | Linux laptop or desktop; an NVIDIA GPU helps | Strong future trend | Yes (workshop) |
| 7 | [Finding and fixing graph breaks in torch.compile](07-torch-compile-graph-breaks.md) | Python, PyTorch, reading a large codebase | Intermediate | laptop with 16 GB RAM, Linux or macOS, no GPU | Strong future trend | — |
| 8 | [Remote agent computer: an authenticated MCP server with isolated sandboxes](08-remote-agent-computer-mcp.md) | Python or Go, Docker, Linux, HTTP and OAuth | Intermediate | laptop with Docker and 16 GB RAM | Strong future trend | Yes (workshop) |
| 9 | [Optimizing LLM programs: prompt and few-shot optimizers with DSPy](09-dspy-prompt-optimization.md) | Python, basic machine learning, LLM APIs, basic statistics | Intermediate | laptop plus LLM API credits | Strong future trend | — |
| 10 | [Speculative decoding: verification and drafting](10-speculative-decoding.md) | Python, PyTorch, Triton or CUDA basics, probability | Advanced | one NVIDIA GPU with 16 GB or more | Strong future trend | Yes (workshop) |

## Getting started

1. **Pick issues in week 1.** Example issues in each guide were open and unassigned on 2026-11-21. They are examples; choose current ones with the maintainers.
2. **Check each project's contribution rules** before writing code: DCO sign-off or a CLA, AI-use disclosure, and whether an issue must be accepted or assigned first.
3. **Talk to maintainers first.** Comment on the issue, so a maintainer expects the pull request.

## How hiring managers will judge the work

- **Bring:** merged pull requests with your names, benchmark numbers with the exact command to reproduce them, and a short write-up of what did not work.
- **Prepare to explain:** the trade-off at the centre of your project (correctness against speed, cost against quality) and how you measured it.
