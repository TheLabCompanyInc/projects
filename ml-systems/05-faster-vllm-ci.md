# Faster vLLM CI

**12 weeks · laptop, no GPU.** Cut the time vLLM's test system (CI) takes to tell a contributor whether their change is safe, by running only the tests a change can affect, splitting tests across machines more evenly, and catching flaky tests. Two tracks: an open-source track in vLLM and a self-contained track that needs no upstream merge.

**Difficulty: Beginner**

**Skills to start:** Python, pytest, Git, reading CI configuration files (YAML).

**Why it is worth solving.** vLLM's Q4 2026 roadmap asks to "bring time to signal toward 30 minutes through automatic test selection, pytest-level granularity, automatic sharding, and default job timeouts" and to "improve infrastructure-failure detection, quarantine, and retries, and carry forward flaky-test management" ([#61024](https://github.com/vllm-project/vllm/issues/61024)). Large companies run only the tests a change can affect: Meta's predictive test selection catches most failures while running a fraction of tests ([arXiv 1810.05286](https://arxiv.org/abs/1810.05286)). Flaky builds are a measured, common problem ([arXiv 2602.02307](https://arxiv.org/abs/2602.02307)).

**What students learn (technical)**

- How a large CI pipeline is built: jobs, stages, sharding, caching and timeouts
- Mapping code changes to the tests they can affect, from import graphs and past failures
- Splitting tests across machines by measured run time (a bin-packing problem)
- Telling flaky tests from real failures with reruns and failure history
- Measuring time to signal and the cost of a missed failure

**Track A: open source (vLLM)**

- *Work area, not a fixed issue list.* vLLM's CI work is growing: pull requests labelled `ci/build` went from 1,165 (May–Jul 2026) to 2,058 (Aug–Oct). Pick issues in week 1.
- *Example open items (2026-11-21):* the two roadmap items above; [#57372 recurring flaky infrastructure failures](https://github.com/vllm-project/vllm/issues/57372); [#29440 torch.compile cache reused across unit tests](https://github.com/vllm-project/vllm/issues/29440); the [open CI-failure issues](https://github.com/vllm-project/vllm/issues?q=is%3Aopen+label%3Aci-failure) (11 open).
- *Work:* test selection from changed files, pytest-level sharding, default timeouts, and a flaky-test quarantine list, in vLLM's [Buildkite pipelines](https://github.com/vllm-project/vllm/tree/main/.buildkite) (see the [CI failures guide](https://docs.vllm.ai/en/latest/contributing/ci/failures.html)).
- *Deliverables:* merged CI changes; minutes saved per run; a flaky-test report.

**Track B: self-contained**

- Collect several months of CI history (test results and run times) for a large public repository through the GitHub API.
- Build a test-selection model and a flaky-test detector, and replay past changes to measure what each would have caught.
- *Deliverables:* the tool with tests; a report of failures caught against tests run, and flaky tests found.

**Timeline**

1. Weeks 1–2: map the pipeline; collect run times and failures for each test.
2. Weeks 3–5: select tests from changed files; replay the selection on past changes.
3. Weeks 6–8: add pytest-level sharding by run time and default timeouts.
4. Weeks 9–10: detect flaky tests and keep a quarantine list.
5. Weeks 11–12: contribute upstream (Track A) or finish the replay study (Track B); write up.

**Industry benchmark.** Time to signal per change (the roadmap target is 30 minutes); share of real failures still caught against share of tests run, as reported for predictive test selection (arXiv 1810.05286); flaky-test rate before and after quarantine.

**Team.** One student owns test selection, one sharding and timeouts, and one flaky-test analysis. About 12–15 hours a week each.

**Who's hiring**

- *India:* [Helpshift](https://apply.workable.com/keywords-intl1/jobs/view/730742E7A3.md)
- *Indian startups in this area:* [Keploy](https://lapaasvoice.com/startup/keploy/funding/), [CodeKarma](https://digg.com/tech/fkz8pmfr)
- *Job listings, November 2026:* developer productivity: US 779, India up to 670; site reliability engineer: US 2,107, India up to 13,112; DevOps: US 10,879, India 35,125 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: DevOps 8.2% → 9.1% and LLM inference 1.5% → 2.6% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** Strong for developer-productivity, build and SRE roles; weaker for inference roles. Barrier: low, and it is the easiest way into the vLLM codebase.
