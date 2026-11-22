# Tracing and judging AI agents: OpenTelemetry spans and calibrated LLM judges in MLflow

**12 weeks · laptop plus LLM API credits.** An AI agent answers one request by planning, calling tools, reading results and calling the model again, often dozens of steps. When it fails, the final answer rarely says why. Teams record each run as a trace, a tree of timed spans (one per model call, tool call or sub-agent), in the OpenTelemetry format that the rest of their services already use. They then score traces with LLM judges, because humans cannot read millions of them. That raises two systems problems: storing and searching very large traces without slowing the agent down, and knowing whether a judge's verdict on a 40-step run agrees with what a human would say. MLflow is the open-source platform for both: it ingests OpenTelemetry spans, stores and searches traces, and runs judges over them. Work on its tracing and agent-evaluation code, and measure tracing overhead and judge agreement with human labels. (This is about whole multi-step agent runs and the trace pipeline. Applied-ML project 04 checks RAG faithfulness metrics on single answers, and project 03 fixes answer-extraction scorers in benchmark harnesses.) Two tracks: an open-source track in MLflow and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, basic statistics (agreement, precision and recall, confidence intervals), calling an LLM API, SQL basics, threads and async basics, Git and pull requests.

**Why it is worth solving.** Agent tracing and evaluation are now a standard product category, and most of it is converging on OpenTelemetry.
- OpenTelemetry defines [semantic conventions for generative AI](https://opentelemetry.io/docs/specs/semconv/gen-ai/), including [agent and tool spans](https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-agent-spans/). [OpenLLMetry](https://github.com/traceloop/openllmetry) instruments LLM and agent frameworks with them.
- Observability platforms ship agent tracing: [LangSmith](https://docs.smith.langchain.com/observability), [Langfuse](https://langfuse.com/docs/observability/overview), [Arize Phoenix](https://arize.com/docs/phoenix), [Datadog LLM Observability](https://docs.datadoghq.com/llm_observability/) and [W&B Weave](https://weave-docs.wandb.ai/).
- The clouds offer it as a managed service: [Azure AI Foundry tracing](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/trace), [Vertex AI agent evaluation](https://cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-agents) and [Amazon Bedrock AgentCore observability](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html).
- [MLflow Tracing](https://mlflow.org/docs/latest/genai/tracing/) accepts [OpenTelemetry spans](https://mlflow.org/docs/latest/genai/tracing/opentelemetry/), and [MLflow evaluation](https://mlflow.org/docs/latest/genai/eval-monitor/) runs judges over whole traces and [aligns judges to human feedback](https://mlflow.org/docs/latest/genai/eval-monitor/scorers/llm-judge/alignment/).

Judges on agent runs are not reliable by default. On [AgentRewardBench](https://arxiv.org/abs/2504.08942), 12 LLM judges were scored against expert reviews of 1,302 web-agent trajectories, and no judge was best across all benchmarks. On [TRAIL](https://arxiv.org/abs/2505.08638), 148 human-annotated agent traces with 841 errors, the best model (Gemini 2.5 Pro) scored 11% at finding the errors. Databricks' own posting for its Agent Flywheel team asks for judges calibrated "against expert human ratings" from production traces. The hard parts:
- Exporting spans without blocking the agent's thread, and without losing or duplicating spans when a process exits.
- Ingesting OTLP spans at high rates into a SQL store without exhausting connection pools.
- Searching traces whose span payloads are large.
- Judging a long trace: what to show the judge, and whether it localizes the failing step.
- Measuring judge agreement with humans, with both error directions reported.

**What students learn (technical)**

- Distributed tracing: traces, spans, parent-child context propagation, span attributes and events ([OpenTelemetry SDK spec](https://opentelemetry.io/docs/specs/otel/trace/sdk/))
- The OTLP wire protocol and the span processor and exporter pipeline, including batching and async export ([OTLP](https://opentelemetry.io/docs/specs/otlp/))
- Head and tail sampling, and what each does to the set of traces a judge can see ([sampling](https://opentelemetry.io/docs/concepts/sampling/))
- Storing trace trees in a relational store: schema, connection pooling, nested transactions and search over large payloads
- Concurrency failure modes in telemetry: races between exporters, deadlocks on shared pools, data lost at process exit
- LLM-as-a-judge for multi-step runs: trace-level and step-level judges, agent-as-a-judge ([paper](https://arxiv.org/abs/2410.10934)), position and verbosity bias ([MT-Bench paper](https://arxiv.org/abs/2306.05685))
- Judge calibration: Cohen's kappa, confusion matrices, false-pass and false-fail rates, calibration error, and few-shot alignment of a judge to human labels
- Agent reliability metrics: pass^k over repeated trials ([tau-bench](https://arxiv.org/abs/2406.12045))

**Track A: open source (MLflow)**

- *Work area, not a fixed issue list.* MLflow's GenAI side is growing. Issues and pull requests not written by bots went from 1,606 (May–Jul 2026) to 1,926 (Aug–Oct), and issues alone from 299 to 464. Items labelled `area/tracing` went from 258 to 413, and `area/evaluation` from 115 to 219. New tracing and evaluation issues arrived at 29, 45 and 75 a month in August, September and October, and 48 more in November 1–21. On 2026-11-21, 114 open tracing or evaluation issues had no assignee, and 80 of those had no linked open pull request. Contributors outside the MLflow organization's members and collaborators had 273 pull requests merged in Aug–Oct, from 157 authors.
- *Rules.* Commits need a DCO sign-off (`git commit -s`), not a CLA ([CONTRIBUTING](https://github.com/mlflow/mlflow/blob/master/CONTRIBUTING.md)). A bot [closes pull requests automatically](https://github.com/mlflow/mlflow/blob/master/.github/workflows/auto-close-pr.js) that try to close an issue without the `ready` label, that change more than 100 lines without linking an issue, or that target an issue an earlier open pull request already claims. The first valid pull request gets the issue assigned. Bugs found by probing the code, by hand or with AI tools, with no documented workload that reaches them, are treated as hardening suggestions and may be closed ([Issue Policy](https://github.com/mlflow/mlflow/blob/master/ISSUE_POLICY.md)). So: comment on the issue, agree an approach with a committer, wait for `ready`, then open one pull request. Only 34 open issues across the whole repository were both `ready` and unassigned on 2026-11-21, so getting an issue triaged is part of week 1–2.
- *Example open, unassigned issues (2026-11-21):* [#27117 agreement statistics between LLM judges and human labels](https://github.com/mlflow/mlflow/issues/27117) · [#26489 OTLP span ingestion deadlocks with a small SQLAlchemy pool](https://github.com/mlflow/mlflow/issues/26489) · [#23590 identify the agent root span for evaluation in nested OTLP traces](https://github.com/mlflow/mlflow/issues/23590) · [#26194 human-in-the-loop interrupts and resumes in LangGraph traces](https://github.com/mlflow/mlflow/issues/26194) · [#17367 trace evaluation does not update existing traces](https://github.com/mlflow/mlflow/issues/17367)
- *Notes on these issues.* On #27117 a maintainer asked for a documentation recipe before a new API, so start there. On #26489 a maintainer said they would investigate, so post a reproducer and ask before fixing. #26194 and #23590 need a design agreed on the issue.
- *Work:* take two or three issues to merged pull requests. Bug fixes need a reproducer and a regression test that fails before the fix. Tracing performance changes need before-and-after numbers from MLflow's [tracing benchmark](https://github.com/mlflow/mlflow/tree/master/dev/benchmarks/tracing), which runs on every master commit and publishes a [trend chart](https://mlflow.github.io/mlflow/dev/benchmarks/tracing/).
- *Deliverables:* merged fixes or recipes with tests; before-and-after tracing overhead or judge-agreement measurements.

**Track B: self-contained**

- Build an agent tracing pipeline. Run a tool-calling agent on [tau2-bench](https://github.com/sierra-research/tau2-bench) ([paper](https://arxiv.org/abs/2506.07982)) or [tau-bench](https://github.com/sierra-research/tau-bench), instrument it with OpenTelemetry GenAI spans, and export over OTLP to an MLflow tracking server backed by Postgres. Send the same spans to a second backend such as [Jaeger](https://www.jaegertracing.io/) to check the pipeline is backend-neutral.
- Measure the pipeline at scale: agent latency added per span (synchronous against batched export), spans lost at process exit, and ingestion throughput and trace-search latency as the store grows to 100,000 traces. Compare head sampling with tail sampling that keeps every failed run.
- Calibrate judges against human labels. Write a trace-level judge (did the run succeed?) and a step-level judge (which span went wrong?). Score them against three label sources: tau-bench's database-state check, expert reviews in [AgentRewardBench](https://huggingface.co/datasets/McGill-NLP/agent-reward-bench), and error annotations in [TRAIL](https://huggingface.co/datasets/PatronusAI/TRAIL) (accept its terms on Hugging Face first). Compare judging the full trace, a truncated trace and per-span summaries, then align the judge with a small labelled set and measure on held-out traces.
- *Deliverables:* the pipeline and judges with tests; a report on tracing overhead (p50/p95/p99), ingestion throughput, and judge agreement (kappa, false-pass and false-fail rates, cost per judged trace) for each judge design.

**Timeline**

1. Weeks 1–2: run an MLflow server, trace an agent with autologging and over raw OTLP, run a judge with `mlflow.genai.evaluate`; comment on issues and get one triaged (Track A), or run tau2-bench end to end (Track B).
2. Weeks 3–5: reproduce the chosen issues and agree designs (Track A), or build the OTLP pipeline and the overhead measurements (Track B).
3. Weeks 6–9: fix the issues with tests (Track A), or add sampling, scale tests and the judges with their label sets (Track B).
4. Weeks 10–11: measure overhead, throughput and judge agreement; align judges and re-measure on held-out traces.
5. Week 12: write up.

**Industry benchmark.** [tau-bench](https://github.com/sierra-research/tau-bench) and [tau2-bench](https://github.com/sierra-research/tau2-bench): tool-calling agents in retail, airline and telecom domains, scored by checking the final database state, with pass^k for reliability over repeated trials. [AgentRewardBench](https://arxiv.org/abs/2504.08942): 1,302 web-agent trajectories reviewed by experts, the standard test of LLM judges on agent runs. [TRAIL](https://arxiv.org/abs/2505.08638): 148 agent traces with 841 annotated errors, a test of step-level error localization. There is no industry-standard benchmark for trace ingestion; use MLflow's per-commit [tracing benchmark](https://github.com/mlflow/mlflow/tree/master/dev/benchmarks/tracing) for overhead, and report percentiles, not averages.


**Team.** One student owns the server, the OTLP pipeline and scale tests, one the fixes or the judges, and one the label sets, agreement statistics and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8940421002), [LangChain](https://jobs.ashbyhq.com/langchain/b23ea9af-c6dc-40fa-86ce-75042b905173), [Arize AI](https://job-boards.greenhouse.io/arizeai/jobs/6128122004)
- *India:* [Databricks Bengaluru](https://databricks.com/company/careers/open-positions/job?gh_jid=8924868002), [Rubrik](https://job-boards.greenhouse.io/embed/job_app?for=rubrik&token=8318044)
- *Indian startups in this area:* [Maxim AI](https://www.business-standard.com/companies/start-ups/ai-app-evaluation-platform-maxim-ai-raises-3-mn-led-by-elevation-capital-124061801092_1.html), [Portkey](https://inc42.com/buzz/portkey-bags-15-mn-to-help-enterprises-manage-ai-spending/)
- *Job listings, November 2026:* Databricks: US 3,265, India 6,375; LLM: US 7,914, India 22,402 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: AI agents 10.6% → 20.3% and LLM evaluation 1.7% → 4.3% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for AI-platform, LLMOps, observability and agent-evaluation roles. Barrier: moderate (Python, telemetry concurrency and evaluation statistics).
