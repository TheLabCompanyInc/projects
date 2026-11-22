# SLO burn-rate alerting: Prometheus rules, OpenTelemetry and error budgets

**12 weeks · laptop or one small VM.** On-call engineers should be paged when users are affected, not when one CPU spikes. A service-level objective (SLO) sets a target, such as 99.9% of requests succeeding over 30 days, and the error budget is the 0.1% that may fail. Burn-rate alerts fire when that budget is being spent too fast, over a long and a short window at once, so they catch real incidents quickly and stop firing soon after recovery. Instrument a service with OpenTelemetry, compute service-level indicators (SLIs) with Prometheus recording rules, and route multiwindow burn-rate alerts through Alertmanager to a chat channel. Work on Prometheus's rule-evaluation and alerting code, and measure alert quality on injected incidents. Two tracks: an open-source track in Prometheus and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Linux and containers, HTTP services, basic statistics (rates, percentiles, histograms), Prometheus and PromQL basics, reading Go code.

**Why it is worth solving.** Burn-rate alerting on SLOs is standard across monitoring products: [Google Cloud](https://cloud.google.com/stackdriver/docs/solutions/slo-monitoring/alerting-on-budget-burn-rate), [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-ServiceLevelObjectives.html), [Datadog](https://docs.datadoghq.com/service_management/service_level_objectives/burn_rate/), [Grafana](https://grafana.com/docs/grafana-cloud/alerting-and-irm/slo/) and [Honeycomb](https://docs.honeycomb.io/notify/alert/slos/) all ship it. The method comes from Google's SRE workbook: for a 99.9% SLO, page at 14.4× burn over 1 hour (2% of budget) and 6× over 6 hours (5%), and open a ticket at 1× over 3 days (10%), each with a short window that must also be burning ([alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)). In open source, [Sloth](https://github.com/slok/sloth) and [Pyrra](https://github.com/pyrra-dev/pyrra) generate these rules for Prometheus, and [OpenSLO](https://openslo.com/) is a vendor-neutral SLO format. The hard parts sit underneath the rules: recording rules evaluated on a consistent view of data, alert state that survives restarts, latency SLIs computed correctly from histograms, and alerts that do not flap.

**AI angle.** LLM inference adds latency SLIs that request duration alone hides. OpenTelemetry's GenAI conventions define `gen_ai.server.time_to_first_token` and `gen_ai.server.time_per_output_token` ([GenAI metrics](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-metrics.md), in development). vLLM exports `vllm:time_to_first_token_seconds`, `vllm:request_time_per_output_token_seconds` and `vllm:request_queue_time_seconds` as Prometheus histograms ([vLLM metrics](https://docs.vllm.ai/en/latest/design/metrics.html)). A time-to-first-token (TTFT) SLO with burn-rate alerts is a natural extension of Track B.

**What students learn (technical)**

- SLIs, SLOs and error budgets: choosing good and valid events, windows and targets ([monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/))
- Multiwindow, multi-burn-rate alerting, and its trade-offs in precision, recall, detection time and reset time
- Instrumentation and pipelines: OpenTelemetry SDKs, the [Collector](https://opentelemetry.io/docs/collector/), and metric naming and cardinality
- Latency SLIs from histograms: bucket choice, `histogram_quantile` error, and native histograms ([histograms](https://prometheus.io/docs/practices/histograms/), [native histograms](https://prometheus.io/docs/specs/native_histograms/))
- How Prometheus evaluates [recording](https://prometheus.io/docs/prometheus/latest/configuration/recording_rules/) and [alerting rules](https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/): groups, intervals, pending and firing state, `for` and `keep_firing_for`
- Testing rules offline with `promtool test rules` ([unit testing](https://prometheus.io/docs/prometheus/latest/configuration/unit_testing_rules/))
- Alert routing: grouping, inhibition, silences, and a watchdog alert that always fires ([Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/))

**Track A: open source (Prometheus)**

- *Work area, not a fixed issue list.* Prometheus is growing. Issues and pull requests not written by bots went from 551 (May–Jul 2026) to 701 (Aug–Oct); issues alone held steady at 83 and 81. On 2026-11-21, 311 of 528 open issues had no assignee and no linked pull request. New issues arrive at 21–36 a month, and 51 arrived in November 1–20. 211 pull requests from 104 authors outside the project's members and collaborators were merged in Aug–Oct. Claim an issue by commenting on it first. Discuss larger changes on the mailing list before coding. Sign off every commit under the DCO, and include tests for each fix ([CONTRIBUTING](https://github.com/prometheus/prometheus/blob/main/CONTRIBUTING.md)). Pick and claim yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#12275 recording rule groups don't have a consistent view of data](https://github.com/prometheus/prometheus/issues/12275) · [#12714 persisted alert state can be assigned to the wrong rule after a restart](https://github.com/prometheus/prometheus/issues/12714) · [#10536 recovery rules for alerting](https://github.com/prometheus/prometheus/issues/10536) · [#17273 expose activeAt for alert templating](https://github.com/prometheus/prometheus/issues/17273) · [#19540 metric value at the time an alert resolves](https://github.com/prometheus/prometheus/issues/19540)
- *Work:* take two or three issues to merged pull requests in the [rules package](https://github.com/prometheus/prometheus/tree/main/rules). Bug fixes need a reproducer and a regression test that fails before the fix. #12275 and #10536 change rule semantics, so post a design on the issue and agree on it with maintainers before coding. Show each fix's effect on the burn-rate rules from Track B. [Alertmanager](https://github.com/prometheus/alertmanager) is a second upstream target with the same rules.
- *Deliverables:* merged fixes with tests; before-and-after alert timelines on a replayed incident.

**Track B: self-contained**

- Instrument a small HTTP service, or the [OpenTelemetry demo](https://github.com/open-telemetry/opentelemetry-demo), with OpenTelemetry. Send metrics through the Collector to Prometheus.
- Define an availability SLI and a latency SLI (share of requests under a threshold), set 30-day SLOs, and write recording rules and multiwindow burn-rate alerts by hand. Generate the same alerts with Sloth or Pyrra and compare the rules.
- Route pages and tickets to different chat channels through Alertmanager. Every alert carries a runbook link, the webhook URL is kept in a secret store, and a watchdog alert proves the pipeline is alive.
- Inject incidents (a sudden outage, a slow 2% error leak, latency creep, a Collector outage, a label-cardinality spike) and measure each alert strategy against the SRE workbook's four attributes. Compare with a static threshold alert as a baseline. Test every rule with `promtool test rules`.
- Optional AI extension: serve a small model with vLLM on the CPU and add a TTFT SLO.
- *Deliverables:* the stack as code; rule unit tests; an alert-quality report per strategy and incident type.

**Timeline**

1. Weeks 1–2: run the stack locally; build Prometheus from source and run the rules tests; claim issues (Track A) or instrument the service (Track B).
2. Weeks 3–5: reproduce the chosen issues with tests and post designs (Track A), or write the SLIs, recording rules and burn-rate alerts (Track B).
3. Weeks 6–9: fix the issues (Track A), or add routing, the Sloth or Pyrra comparison and fault injection (Track B).
4. Weeks 10–11: replay incidents and measure alert quality for each strategy and fix.
5. Week 12: write up.

**Industry benchmark.** The SRE workbook's evaluation of alerting strategies ([alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)): precision, recall, detection time and reset time, for each strategy in its table, from a static threshold to multiwindow multi-burn-rate. Use the same set of injected incidents for every strategy, report the share of error budget spent before the first page, and use the rules generated by Sloth and Pyrra as an open-source reference.

**Team.** One student owns instrumentation and the stack, one the Prometheus fixes or the rules and routing, and one fault injection, measurement and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Honeycomb](https://job-boards.greenhouse.io/honeycomb/jobs/5452584008), [Grafana Labs](https://job-boards.greenhouse.io/grafanalabs/jobs/6130907004), [Zscaler](https://job-boards.greenhouse.io/zscaler/jobs/5277461007)
- *India:* [Okta](https://job-boards.greenhouse.io/okta/jobs/8260950), [Zscaler](https://job-boards.greenhouse.io/zscaler/jobs/5279058007)
- *Indian startups in this area:* [SigNoz](https://jobs.ashbyhq.com/SigNoz/cad41ada-ef6b-4539-8f37-31666ea16ae7), [Last9](https://last9.io/careers/)
- *Job listings, November 2026:* site reliability engineer: US 2,107, India up to 13,112; DevOps: US 10,879, India 35,125 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: observability 2.9% → 5.1% and DevOps 8.2% → 9.1% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for site reliability, observability and platform roles at entry level. Barrier: low to medium (open-source tools on a laptop; Go for Track A).
