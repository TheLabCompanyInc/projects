# AI-agent CI shepherd

**12 weeks · laptop and an LLM API key, no GPU.** Build an AI agent that reads failed test runs, groups related failures and names the likely cause (a real bug, a flaky test or broken infrastructure). Building the agent is the easy part; the real work is the evaluation harness that proves whether it is right. Two tracks: an open-source track in vLLM and a self-contained track that needs no upstream merge.

**Difficulty: Beginner to intermediate**

**Skills to start:** Python, using an LLM API, reading test logs, an introductory statistics course (hypothesis tests, confidence intervals).

**Why it is worth solving.** vLLM's Q4 2026 roadmap asks to "develop agent-assisted reviewers and CI shepherds, with checks for unit-test quality" ([#61024](https://github.com/vllm-project/vllm/issues/61024)). Maintainers of large projects spend hours a week sorting test failures by hand. Most AI-agent demos are never measured; companies hiring for AI tooling look for people who can show, with numbers, when an agent is right and when it is not. SWE-bench set that standard for coding agents ([arXiv 2310.06770](https://arxiv.org/abs/2310.06770)).

**What students learn (technical)**

- Designing an evaluation harness: a labelled dataset, a frozen test split, baselines, metrics and pass criteria fixed before tuning
- Labelling data reliably: a label guide, two independent labellers, and agreement statistics (Cohen's kappa)
- Statistics for comparing two systems on the same cases: paired tests and clustered bootstrap intervals
- Classification metrics: per-class precision and recall, macro-F1, confusion matrices
- Building tools for an AI agent with Model Context Protocol (MCP): tool design, inputs, outputs and permissions
- Parsing and grouping logs: error signatures, stack traces, clustering failures with the same root cause
- Running a pilot with real users and measuring whether it saves them time

**The evaluation harness (the core of the project)**

The design follows published practice for agent evaluation: Anthropic's [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (tasks, multiple trials, graders, transcripts), OpenAI's [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/) (human-validated labels), [τ-bench](https://arxiv.org/abs/2406.12045) (consistency across repeated trials) and [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) (statistics for comparing systems).

1. **Label guide.** One page defining each class: real bug, flaky test, infrastructure problem, and "unknown", with two examples per class.
2. **Human-validated labels.** Label at least 300 past failures. Two students label every case independently and a third settles disagreements, as SWE-bench Verified did with human annotators. Report Cohen's kappa; refine the guide until it reaches at least 0.61, the lower bound of "substantial" agreement ([Landis and Koch, 1977](https://www.jstor.org/stable/2529310)), before using the labels. Record which failures share a root cause.
3. **Frozen split by date.** The oldest 70% for development, the newest 30% for the final test, run once at the end. Using the newest failures also lowers the chance that the model saw them in training.
4. **Baselines.** The agent must beat three simpler methods on the same cases: always guess the most common class; a rule-based matcher on error signatures; and a single LLM call with no tools.
5. **Repeated trials.** Run each case at least five times, because model outputs vary. Report the average, and how often the agent gives the same answer on every trial (the pass^k idea from τ-bench).
6. **Metrics.**
   - Precision and recall per class, macro-F1, and a confusion matrix.
   - For grouping: pairwise precision and recall of "same root cause".
   - Accuracy when the agent may answer "unknown", and how often it does.
   - Cost and seconds per triage.
7. **Statistics.** Compare the agent and each baseline on the same cases with a paired test, not by checking whether separate confidence intervals overlap. Failures with the same root cause are not independent, so resample by root cause (a clustered bootstrap) when computing 95% intervals, as the error-bars paper recommends.
8. **Read the transcripts.** For every wrong answer on the development split, read the agent's full record of tool calls and reasoning, and log why it failed: wrong tool, missing context or a bad label.
9. **Pass criteria, written in week 2 before tuning.** For example: the agent beats the best baseline on macro-F1 on the test split, with the paired difference's 95% interval above zero; and precision on "real bug" is at least 0.9, because false alarms waste maintainers' time.
10. **Two suites.** Keep the frozen test split as a quality benchmark, and a small set of fixed cases as a regression suite that runs on every change to the agent.
11. **Live check (Track A).** Maintainers rate each report as useful or not, and say how long triage took with and without it.

**Track A: open source (vLLM)**

- *Work area, not a fixed issue list.* vLLM's CI work is growing (pull requests labelled `ci/build` went from 1,165 in May–Jul 2026 to 2,058 in Aug–Oct), and agent-assisted review is a new roadmap item.
- *Example open items (2026-11-21):* the [open CI-failure issues](https://github.com/vllm-project/vllm/issues?q=is%3Aopen+label%3Aci-failure) (11 open); [#57372 recurring flaky infrastructure failures](https://github.com/vllm-project/vllm/issues/57372).
- *Work:* build the labelled set from vLLM's own failure history; triage live failures; share reports with maintainers; contribute fixes for failures the agent explains.
- *Deliverables:* the harness and its results; maintainer ratings from the live check; any fixes merged.

**Track B: self-contained**

- Build the same harness for any large public repository's CI history, collected through the GitHub API, and the agent as an MCP server ([MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)).
- For the log-grouping step alone, also test on [Loghub](https://github.com/logpai/loghub), a standard collection of system logs.
- *Deliverables:* the published labelled set and label guide; the harness; results against all baselines.

**Timeline**

1. Weeks 1–2: label guide, first 100 labels, agreement check; write the pass criteria and the regression cases.
2. Weeks 3–4: finish the labelled set; freeze the split; build the three baselines.
3. Weeks 5–8: build the MCP tools and the agent; iterate on the development split only.
4. Weeks 9–10: one run of five trials per case on the frozen test split; paired comparison with the baselines; error analysis from transcripts and the confusion matrix.
5. Weeks 11–12: live check with maintainers (Track A) or a second repository (Track B); write up.

**Industry benchmark.** The team's frozen, human-validated test split, built and analysed with the published methods above; log-grouping accuracy on Loghub.

**Team.** One student owns the labels and agreement, one the baselines and metrics, and one the agent and its tools. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Composio](https://jobs.ashbyhq.com/composio), [Emergent](https://job-boards.greenhouse.io/emergentlabsinc)
- *India:* [Composio](https://jobs.ashbyhq.com/composio), [Emergent](https://job-boards.greenhouse.io/emergentlabsinc)
- *Indian startups in this area:* [Keploy](https://lapaasvoice.com/startup/keploy/funding/), [CodeKarma](https://digg.com/tech/fkz8pmfr), [LatentForce](https://builtin.com/articles/latentforce-raises-1m-seed-round-20251219), [Maxim AI](https://www.getmaxim.ai/careers)
- *Job listings, November 2026:* agentic AI: US 381, India up to 11,428; site reliability engineer: US 2,107, India up to 13,112 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: AI agents 10.6% → 20.3% and LLM evaluation 1.7% → 4.3% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** Strong for AI-tooling, agent-evaluation and developer-productivity roles. Barrier: low.
