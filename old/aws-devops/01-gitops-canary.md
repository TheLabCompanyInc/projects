# Keyless GitOps and canary releases: Argo CD, Argo Rollouts and workload identity

**12 weeks · laptop (local kind cluster).** A deployment pipeline should leave no long-lived cloud keys in CI, keep Git as the only record of what runs, and send each new version to a small share of users first, rolling back on its own when metrics go bad. CI exchanges a short-lived OpenID Connect (OIDC) token for registry access, pushes a signed image, and updates a config repository. Argo CD reconciles the cluster to that repository, and Argo Rollouts steps traffic up only while error-rate and latency checks pass. Work on Argo CD's sync, health and progressive-sync code, and measure delivery with the DORA metrics. Two tracks: an open-source track in Argo CD and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** containers and images, Git branching and pull requests, CI pipeline basics, Kubernetes objects (Deployment, Service, namespaces), identity and access policies, reading Go code.

**Why it is worth solving.** Canary releases with automated analysis are standard across platforms. [AWS CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations.html) shifts traffic in canary and linear steps, [Google Cloud Deploy](https://cloud.google.com/deploy/docs/deployment-strategies/canary) runs canary phases on Kubernetes, and [Spinnaker](https://spinnaker.io/docs/guides/user/canary/) compares canary metrics against a baseline before promotion. Google's SRE workbook treats canarying as a way to catch a bad change before it reaches most users ([canarying releases](https://sre.google/workbook/canarying-releases/)). On Kubernetes, [Argo Rollouts](https://argoproj.github.io/argo-rollouts/) and [Flagger](https://fluxcd.io/flagger/) run canaries gated by metric queries ([analysis](https://argoproj.github.io/argo-rollouts/features/analysis/)). GitOps, where a controller continuously pulls desired state from Git ([OpenGitOps principles](https://opengitops.dev/)), is the usual way to drive them. Keyless CI uses workload identity: the CI job gets a short-lived OIDC token and the cloud trusts it for one repository and branch ([GitHub OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect)), with no stored secret to leak. The hard parts are getting ordering right: sync waves, hooks and health checks that decide when a step is "done". Others are progressive sync across many applications, and analysis that fails safe when metrics are missing.

**AI angle.** Model and LLM deployments need the same progressive delivery, with different signals. [KServe](https://kserve.github.io/website/docs/model-serving/predictive-inference/rollout-strategies/canary-example) sends a share of traffic to a new model revision with `canaryTrafficPercent`, but promotion and rollback are manual edits. [vLLM](https://docs.vllm.ai/en/latest/design/metrics.html) exposes Prometheus histograms such as `vllm:time_to_first_token_seconds` and `vllm:e2e_request_latency_seconds`. An Argo Rollouts analysis on those metrics turns a manual model swap into an automated, reversible canary.

**What students learn (technical)**

- Workload identity federation: OIDC tokens, audience and subject claims, and trust policies scoped to one repository and branch
- Supply-chain integrity: immutable image tags, keyless signing ([Sigstore cosign](https://docs.sigstore.dev/cosign/signing/overview/)) and provenance ([SLSA](https://slsa.dev/))
- GitOps reconciliation: desired versus live state, drift detection, self-heal and pruning ([Argo CD](https://argo-cd.readthedocs.io/en/stable/))
- Ordering a sync: sync phases, waves and hooks ([sync waves](https://argo-cd.readthedocs.io/en/stable/user-guide/sync-waves/)), and resource health assessment ([health](https://argo-cd.readthedocs.io/en/stable/operator-manual/health/))
- Progressive delivery: canary steps, metric-gated analysis, automated abort and rollback; rolling changes across many applications ([Progressive Syncs](https://argo-cd.readthedocs.io/en/stable/operator-manual/applicationset/Progressive-Syncs/))
- Least-privilege access for the deploy controller ([RBAC](https://argo-cd.readthedocs.io/en/stable/operator-manual/rbac/))
- Measuring delivery: deployment frequency, lead time, change failure rate and time to restore ([DORA four keys](https://dora.dev/guides/dora-metrics-four-keys/))

**Track A: open source (Argo CD)**

- *Work area, not a fixed issue list.* Argo CD is growing. Issues and pull requests not written by bots went from 940 (May–Jul 2026) to 1,096 (Aug–Oct), and issues alone from 290 to 338. On 2026-11-21, 2,859 of 3,587 open issues had no assignee and no linked pull request. New issues arrive at 94–134 a month, so the pool will not run out. 307 pull requests from 148 authors outside the project's members and collaborators were merged in Aug–Oct. Bug fixes can go straight to a pull request. New features need an enhancement proposal first, and larger changes a design document ([code contributions](https://argo-cd.readthedocs.io/en/latest/developer-guide/code-contributions/)). Every commit needs a DCO sign-off, and pull requests without unit or end-to-end tests "are unlikely to be merged" ([PR template](https://github.com/argoproj/argo-cd/blob/master/.github/pull_request_template.md)). Comment on an issue to say you are taking it, and pick yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#31125 a resumed Job is reported Healthy while it still runs, so a hook Job ends early](https://github.com/argoproj/argo-cd/issues/31125) · [#25193 Prune=confirm leaves a Progressive Sync application in a sync loop](https://github.com/argoproj/argo-cd/issues/25193) · [#30531 sync-wave delay blocks an operation processor](https://github.com/argoproj/argo-cd/issues/30531) · [#27978 trigger RollingSync only for chosen source changes](https://github.com/argoproj/argo-cd/issues/27978) · [#31122 accept API bearer tokens from additional trusted OIDC issuers](https://github.com/argoproj/argo-cd/issues/31122)
- *Work:* take two or three issues to merged pull requests. Bug fixes need a reproducer on a kind cluster and a regression test that fails before the fix. #27978 and #31122 are features: post a short proposal on the issue and wait for triage before writing code. Set up the build with the [toolchain guide](https://argo-cd.readthedocs.io/en/stable/developer-guide/toolchain-guide/).
- *Deliverables:* merged fixes with tests; for each one, a before-and-after trace of the sync or rollout it changes.

**Track B: self-contained**

- Build the pipeline end to end: a CI job that tests, builds and signs an image and pushes it to a registry using an OIDC-federated role with no stored keys. Use a cloud registry such as [Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html) or a local [registry](https://distribution.github.io/distribution/). The job then commits the new tag to a config repository.
- Argo CD on a [kind](https://kind.sigs.k8s.io/) cluster syncs that repository. Argo Rollouts runs a 10% → 50% → 100% canary gated by Prometheus queries on error rate and p95 latency.
- Inject bad releases (higher error rate, slower responses, crash on start, a release that emits no metrics) and record whether the analysis aborts, how long it takes, and how often a good release is wrongly aborted.
- Write down the security chain: who can merge, which repository and branch can assume the role, what the role can push, who can change the config repository, and which namespaces Argo CD can write.
- *Deliverables:* the pipeline and manifests in a repository; a fault-injection report; DORA metrics over at least 30 deployments.

**Timeline**

1. Weeks 1–2: kind cluster, Argo CD and Argo Rollouts installed; build Argo CD from source and run its tests; pick issues (Track A) or set up the OIDC trust and registry (Track B).
2. Weeks 3–5: reproduce the chosen issues with tests and post proposals (Track A), or build CI, signing and the config-repository update (Track B).
3. Weeks 6–9: fix the issues (Track A), or add the canary, the analysis templates and fault injection (Track B).
4. Weeks 10–11: measure detection time, false aborts and DORA metrics; trace each fix's effect.
5. Week 12: write up.

**Industry benchmark.** The [DORA four keys](https://dora.dev/guides/dora-metrics-four-keys/): deployment frequency, lead time for changes, change failure rate and failed-deployment recovery time, compared with DORA's published levels through its [Quick Check](https://dora.dev/quickcheck/). For the canary itself, report detection time and the share of releases wrongly promoted or wrongly aborted over the injected faults, following the [SRE workbook](https://sre.google/workbook/canarying-releases/). Report medians and p95, not averages.

**Team.** One student owns the cluster, CI and identity setup, one the Argo CD fixes or the canary and analysis, and one fault injection, measurement and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Harness](https://job-boards.greenhouse.io/harnessinc/jobs/5249667007), [GitLab](https://job-boards.greenhouse.io/gitlab/jobs/8687958002), [Elastic](https://job-boards.greenhouse.io/elastic/jobs/8240105)
- *India:* [Harness](https://job-boards.greenhouse.io/harnessinc/jobs/5223838007), [GitLab](https://job-boards.greenhouse.io/gitlab/jobs/8916232002), [Zscaler](https://job-boards.greenhouse.io/zscaler/jobs/5270971007)
- *Indian startups in this area:* [Devtron](https://devtron.keka.com/careers)
- *Job listings, November 2026:* Kubernetes: US 10,104, India 22,948; DevOps: US 10,879, India 35,125 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: DevOps 8.2% → 9.1% and security 2.6% → 3.6% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for platform, DevOps and release-engineering roles. Barrier: medium (Kubernetes and Go; a laptop is enough).
