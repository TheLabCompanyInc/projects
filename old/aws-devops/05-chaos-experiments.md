# Chaos experiments with automatic stop conditions: LitmusChaos probes and SLO-based aborts

**12 weeks · laptop (kind cluster) or a small cloud sandbox.** A service is only resilient if it survives the failures it was designed for, and the only way to know is to cause them on purpose. A chaos experiment states a hypothesis about steady state, injects a fault, and halts itself automatically the moment users would be hurt. Build hypothesis-driven experiments on Kubernetes with LitmusChaos, bind each one to a service-level objective (SLO) check that aborts it, and run a game day. Include an AI inference service among the targets. Two tracks: an open-source track in LitmusChaos and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Kubernetes basics (pods, deployments, services), Linux and networking, Prometheus metrics and alerting, reading Go code.

**Why it is worth solving.** Chaos engineering defines a measurable steady state, predicts that it holds, and injects real-world failures to test the prediction ([Principles of Chaos Engineering](https://principlesofchaos.org/)). Every major tool now ships an automatic abort for the same reason: an experiment that cannot stop itself is an outage. AWS Fault Injection Service binds experiments to alarms and halts them when one fires ([stop conditions](https://docs.aws.amazon.com/fis/latest/userguide/stop-conditions.html)). Chaos Mesh workflows abort on a failed status check ([`abortWithStatusCheck`](https://chaos-mesh.org/docs/status-check-in-workflow/)). LitmusChaos probes stop a fault when the probe fails (`stopOnFailure`, [probes](https://docs.litmuschaos.io/docs/concepts/probes)). Azure offers a managed service too ([Chaos Studio](https://learn.microsoft.com/en-us/azure/chaos-studio/chaos-studio-overview)). AI serving stacks test failure the same way. NVIDIA Dynamo's fault-tolerance suite kills vLLM, SGLang and TRT-LLM workers mid-request with SIGKILL or SIGTERM, then checks that the request migrates to a replacement worker ([migration tests](https://github.com/ai-dynamo/dynamo/tree/main/tests/fault_tolerance/migration)). It also terminates each member of a 3-node etcd cluster, the leader included, while inference runs ([etcd HA tests](https://github.com/ai-dynamo/dynamo/tree/main/tests/fault_tolerance/etcd_ha)). The hard parts are writing a stop condition that fires on user impact and not on noise, limiting blast radius, and proving the abort works before trusting it.

**What students learn (technical)**

- Steady-state hypotheses and service-level indicators: latency percentiles, error rate, availability
- Stop conditions: SLO burn-rate alerts with long and short windows ([SRE workbook](https://sre.google/workbook/alerting-on-slos/)), probe modes (start, end, continuous, during chaos) and abort semantics ([Litmus probes](https://docs.litmuschaos.io/docs/concepts/probes))
- Fault types and how they are injected: pod and node loss, network latency and loss, CPU and memory stress, DNS and HTTP faults, time skew ([litmus-go](https://github.com/litmuschaos/litmus-go))
- Blast radius: targeting by label and namespace, least-privilege service accounts, and why a misconfigured selector is the most dangerous bug
- Kubernetes failure handling: readiness and liveness probes, PodDisruptionBudgets, rescheduling and autoscaling delays
- Failure in inference serving: in-flight streaming requests, worker restarts, request migration and dependency loss (etcd, message bus)
- Recovery measurement and blameless write-ups: time to detect, time to halt, time to restore ([DORA four keys](https://dora.dev/guides/dora-metrics-four-keys/))

**Track A: open source (LitmusChaos)**

- *Work area, not a fixed issue list.* LitmusChaos, a CNCF chaos-engineering project, is active again after a summer dip. Issues and pull requests not written by bots went from 104 (May–Jul 2026) to 85 (Aug–Oct), then 55 in October and 46 in November 1–21 alone. Issues alone went from 34 to 36. On 2026-11-21, 200 open issues had no assignee and no linked open pull request, and 5–22 new issues arrive each month. Forty pull requests from 20 authors outside the project were merged in Aug–Oct. Contributions need a DCO sign-off on every commit, fixes need tests, and large changes should be discussed with maintainers first ([CONTRIBUTING](https://github.com/litmuschaos/litmus/blob/master/CONTRIBUTING.md)). The issues below are examples: pick and announce yours in week 1, and check each thread for earlier volunteers.
- *Example open, unassigned issues (2026-11-21):* [#4146 a probe with stopOnFailure cleans up pods despite jobCleanUpPolicy retain](https://github.com/litmuschaos/litmus/issues/4146) · [#3704 pod-delete does not stop when chaos is terminated](https://github.com/litmuschaos/litmus/issues/3704) · [#4576 authentication for the Prometheus resilience probe](https://github.com/litmuschaos/litmus/issues/4576) · [#5733 non-deterministic resilience score from random map iteration](https://github.com/litmuschaos/litmus/issues/5733) · [#5734 a pod time-skew fault for certificate and token expiry](https://github.com/litmuschaos/litmus/issues/5734)
- *Work:* take two or three issues to merged pull requests. Each of these issues touches stop and abort behaviour, SLO probes or fault coverage. Bug fixes need a reproducer on a kind cluster and a regression test that fails before the fix. A new fault needs a chart entry and an end-to-end run against a sample app.
- *Deliverables:* merged fixes with tests; a before-and-after demonstration that the abort path halts the fault within its stated time.

**Track B: self-contained**

- Run a small service on two node groups (kind on a laptop, or a cloud sandbox), with a load generator such as [k6](https://github.com/grafana/k6) and Prometheus with [Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/). Add a small CPU-hosted inference server with two replicas behind a load balancer, serving streamed responses.
- Write at least four experiments, each with a written hypothesis and a stop condition: loss of one node group, injected network latency to a dependency, a failed dependency (database or key-value store), and killing an inference replica mid-stream. Bind each stop condition to a multiwindow burn-rate alert and a Litmus probe with `stopOnFailure`. As one option, repeat one experiment with a managed service (AWS FIS or Azure Chaos Studio).
- Test the stop conditions themselves. Deliberately break each one (wrong query, wrong threshold, wrong selector) and show that a pre-flight check catches it before the fault runs.
- Run a game day in which a teammate acts as on-call and follows the runbook.
- *Deliverables:* experiment definitions and stop conditions in Git; for each experiment, time to detect, time to halt, time to recover and requests failed (in-flight streams separately); fixes for every failed hypothesis with a re-run; a blameless write-up of the game day.

**Timeline**

1. Weeks 1–2: set up the cluster, Litmus ([repository](https://github.com/litmuschaos/litmus)), Prometheus and the sample and inference services; run one pod-delete experiment end to end; pick issues (Track A).
2. Weeks 3–4: define SLIs, SLOs and burn-rate alerts; reproduce the chosen issues with tests (Track A).
3. Weeks 5–7: write the experiments with probes and stop conditions; fix issues (Track A).
4. Weeks 8–9: break the stop conditions on purpose and add pre-flight checks; fix every failed hypothesis.
5. Weeks 10–11: game day and re-runs; measure detection, halt and recovery times.
6. Week 12: write-up.

**Industry benchmark.** The Google SRE workbook's multiwindow burn-rate alert ([alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)) is the standard stop condition: page when 2% of a 30-day error budget burns in one hour (burn rate 14.4), confirmed over a 5-minute window. Report, per experiment, time from fault to halt against that alert and time to restore service (one of the [DORA four keys](https://dora.dev/guides/dora-metrics-four-keys/)). Following Dynamo's fault-tolerance suite, inference experiments should report whether in-flight requests completed, migrated or failed. Report percentiles over repeated runs, not single runs.

**Team.** One student owns the cluster, services and load generation, one the experiments, probes and stop conditions (plus the Track A fixes), and one measurement, the game day and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Harness](https://www.harness.io/company/jobs/apply?gh_jid=5266036007), [Temporal](https://jobs.ashbyhq.com/temporal/af8d1e25-14b1-476d-a079-0d72cc5fdcd8), [Gremlin](https://job-boards.greenhouse.io/gremlin/jobs/8633459002)
- *India:* [Databricks](https://databricks.com/company/careers/open-positions/job?gh_jid=8788176002), [MongoDB](https://www.mongodb.com/careers/job/?gh_jid=8184637)
- *Indian startups in this area:* [Last9](https://inc42.com/buzz/last9-raises-11-mn-series-a-round-led-by-sequoia-capital-india), [CtrlB](https://inc42.com/buzz/ctrlb-raises-2-5-mn-to-help-enterprises-cut-observability-costs)
- *Job listings, November 2026:* site reliability engineer: US 2,107, India up to 13,112; Kubernetes: US 10,104, India 22,948 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: observability 2.9% → 5.1% and DevOps 8.2% → 9.1% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for SRE, platform and reliability roles at entry level. Barrier: low to medium (a laptop and Kubernetes basics).
