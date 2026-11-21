# AWS DevOps and SRE intern projects

As of 2026-10-31

This document contains six intern project specifications. Each follows the same format: what to build, requirements, security, failure scenarios, a troubleshooting path and learning objectives. Each is sized for one intern or a pair, over about 12 weeks.

These projects use the standard tools and practices of professional DevOps and site reliability engineering (SRE) teams. They differ from the open-source project list in this folder in one way: each is a self-contained build, so its results are not reviewed by outside maintainers or measured on a public benchmark. They prepare an intern for DevOps, SRE, platform and cloud roles.

## Roles each project prepares for

Each role below is a current India posting, opened and read on 2026-10-31. All but one are on LinkedIn.

| Project | Role it prepares for | Example posting and what it asks for |
| --- | --- | --- |
| 1. Keyless GitOps deployment | Platform or DevOps engineer | Cardinal Health, Bengaluru: Terraform and GitOps with Argo CD or Flux for repeatable, auditable deployments ([posting](https://in.linkedin.com/jobs/view/4482527626)). Saviynt, Bengaluru: GitLab CI with Argo CD and Argo Rollouts, and Terraform modules at scale ([posting](https://in.linkedin.com/jobs/view/4481537300)). |
| 2. SLO burn-rate alerting | Site reliability engineer | JumpCloud, Bengaluru: "Operationalize SLIs, SLOs, and error budgets" (service-level indicators and objectives) and build end-to-end observability ([posting](https://in.linkedin.com/jobs/view/4473121141)). HCLTech, Bengaluru: SLI/SLO and error-budget frameworks and alert quality ([posting](https://careers.hcltech.com/job/Senior-SRE-Technical-Specialist/1363673155/)). |
| 3. Drift detection and policy guardrails | DevOps or cloud infrastructure engineer | Newfold Digital, Mumbai: infrastructure as code with Terraform, version-controlled in Git ([posting](https://in.linkedin.com/jobs/view/4469258161)). Netomi, Gurugram: Terraform is mandatory ([posting](https://in.linkedin.com/jobs/view/4476029281)). No India posting found asked for policy as code by name. |
| 4. Event-driven order pipeline | Cloud backend engineer | Zensar, Hyderabad: Lambda, API Gateway, SNS and SQS, with event-driven communication ([posting](https://in.linkedin.com/jobs/view/4479361205)). UST, Thiruvananthapuram (Kerala): Lambda, ECS and DynamoDB ([posting](https://in.linkedin.com/jobs/view/4473615766)). |
| 5. Chaos experiments | Reliability or quality engineer | Ciroos, Bengaluru: "reliability validation and chaos testing" with CI/CD reliability gates ([posting](https://in.linkedin.com/jobs/view/4461086955)). Dedicated chaos-engineering roles are rare in India. |
| 6. Raft key-value store | Distributed systems or storage engineer | eBay, Bengaluru: replication, fault tolerance, durability and recovery for storage systems ([posting](https://in.linkedin.com/jobs/view/4465973670)). Zadara, Bengaluru: distributed algorithms for data placement, replication and erasure coding ([posting](https://in.linkedin.com/jobs/view/4398505846)). |

A US example is Okta's Summer 2026 SRE intern posting, which asks for infrastructure as code ("especially Terraform") and containers such as Docker and Kubernetes ([posting](https://builtin.com/job/okta-site-reliability-engineer-intern-summer-2026-application-ripplematch/7785234)).

## How top DevOps and SRE teams work

Strong teams commonly follow these practices. Each project below applies one or more of them.

- **They measure delivery with four numbers.** The research of DevOps Research and Assessment (DORA) measures deployment frequency, lead time for changes, change failure rate and time to restore service ([DORA four keys](https://dora.dev/guides/dora-metrics-four-keys/)). Project 1 records these metrics.
- **They alert on user impact, not on machines.** Google's SRE practice sets a service-level objective and alerts when the error budget burns too fast ([SRE workbook](https://sre.google/workbook/alerting-on-slos/)). It treats the budget as the agreed level of acceptable risk ([Embracing risk](https://sre.google/sre-book/embracing-risk/)). Project 2 builds this.
- **They limit manual operations work.** Google's SRE teams aim to keep repetitive operational work below 50% of each engineer's time, and to spend the rest on engineering that removes it ([Eliminating toil](https://sre.google/sre-book/eliminating-toil/)). Projects 1 and 3 automate work that teams would otherwise do by hand.
- **They review incidents without blame.** A blameless postmortem identifies the contributing causes of an incident "without indicting any individual or team" ([Postmortem culture](https://sre.google/sre-book/postmortem-culture/)). Project 5 ends each experiment with a written review.
- **They test failure on purpose.** Chaos engineering defines a measurable steady state, predicts that it will hold, and then injects real-world failures to test that prediction ([Principles of Chaos Engineering](https://principlesofchaos.org/)). Project 5 follows this method.
- **They build internal platforms.** Platform teams provide self-service tools so that product teams can deliver safely without becoming infrastructure experts ([CNCF platforms white paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/)). Projects 1 and 3 are typical platform-team work.
- **They use AI on top of strong foundations.** DORA's 2025 report found that AI adoption among software professionals reached 90%, and that AI "amplifies what's already there": strong teams improve, and weak processes are exposed ([Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report), [Google](https://blog.google/technology/developers/dora-report-2025/)). Version control, review and automated testing come first.

---

## 1. Keyless GitOps deployment with canary releases

- **BUILD:** GitHub Actions (OpenID Connect, OIDC) → Amazon ECR → Argo CD → Kubernetes → Argo Rollouts canary
- **FOCUS:** CI/CD security, GitOps, progressive delivery, rollback
- **BOUNDARY:** one stateless service and one cluster; no service mesh
- **DURATION AND COST:** 12 weeks; free on a local [kind](https://kind.sigs.k8s.io/) cluster, apart from a small ECR storage cost
- **DIFFICULTY:** Intermediate; **SKILLS TO START:** Docker, Git, GitHub Actions YAML, Kubernetes basics, AWS IAM

**Project outcome**

Design and implement a deployment pipeline where a merge to `main` builds an image, and Git becomes the only source of truth for what runs. The new version reaches users through an automated canary that rolls back on bad metrics. No long-lived AWS keys are stored anywhere.

**What the intern will build**

```
Pull request merged to main
↓
GitHub Actions build + test
↓
OIDC token → AWS IAM role (no stored keys)
↓
Image pushed to Amazon ECR
↓
Manifest tag bumped in a Git config repository
↓
Argo CD syncs the cluster to Git
↓
Argo Rollouts canary: 10% → 50% → 100%, gated by metrics
```

**Functional requirements**

1. **CI:** build, unit-test and scan the image on every PR; push only from `main`.
2. **Keyless AWS access:** configure GitHub's OIDC trust in AWS and use [configure-aws-credentials](https://github.com/aws-actions/configure-aws-credentials). GitHub documents this as accessing AWS "without needing to store the AWS credentials as long-lived GitHub secrets" ([guide](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services)).
3. **Registry:** an [ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html) repository with immutable tags and a lifecycle policy.
4. **GitOps:** [Argo CD](https://argo-cd.readthedocs.io/en/stable/) watches a separate config repository; drift between Git and the cluster is shown and corrected.
5. **Canary:** [Argo Rollouts](https://argoproj.github.io/argo-rollouts/) steps traffic up, and an analysis step on error rate and latency aborts and rolls back automatically.
6. **Measure:** record the four DORA metrics: deployment frequency, lead time for changes, change failure rate and time to restore service.

**Security requirements**

```
Who can merge to main?
↓
Which repository and branch can assume the AWS role (OIDC subject condition)?
↓
What can the role do in ECR (push only, one repository)?
↓
Who can change the config repository?
↓
What can Argo CD change in the cluster?
```

- Document the IAM trust policy, scoped to the exact repository and branch.
- Document why no AWS keys exist in GitHub secrets.
- Document Argo CD's role-based access control (RBAC) and the namespaces it can write to.

**Failure scenarios to handle**

- OIDC role assumption fails because of a wrong subject or audience condition.
- The image is pushed, but the config repository is never updated.
- Argo CD is out of sync, or an invalid manifest blocks the sync.
- Canary analysis has no metrics, so it passes or fails wrongly.
- A rollback starts while a second deployment is in progress.

**Troubleshooting path**

```
Did CI pass and push the image?
↓
Did the role assumption succeed?
↓
Did the config repository get the new tag?
↓
Did Argo CD detect and sync it?
↓
Did the rollout progress, pause or abort?
↓
Which analysis metric decided it?
```

**Learning objectives**

- CI/CD design
- Workload identity (OIDC) instead of secrets
- GitOps reconciliation
- Progressive delivery and automated rollback
- Kubernetes deployment basics
- DORA metrics

---

## 2. SLO burn-rate alerting to Slack

- **BUILD:** Service → OpenTelemetry Collector → Prometheus → Alertmanager → Slack
- **DESTINATION:** an on-call channel such as `#oncall-alerts`
- **FOCUS:** observability, SLOs, error budgets, alert quality
- **BOUNDARY:** alerts and dashboards for one service; no automated remediation
- **DURATION AND COST:** 12 weeks; free (open source, local or one small VM)
- **DIFFICULTY:** Beginner to intermediate; **SKILLS TO START:** Python or Go, Linux, Docker, Prometheus and PromQL basics

**Project outcome**

Alert on-call engineers only when users are affected. The intern defines an SLO for a service and alerts on how fast its error budget is burning, instead of on raw CPU or single error spikes.

**What the intern will build**

```
Instrumented service (OpenTelemetry SDK)
↓
OpenTelemetry Collector
↓
Prometheus (recording rules for SLIs)
↓
Burn-rate alert rules
↓
Alertmanager (routing, grouping, silences)
↓
Slack #oncall-alerts
```

**Functional requirements**

1. **SLIs:** define availability and latency for the service (good requests ÷ valid requests) and instrument them with [OpenTelemetry](https://opentelemetry.io/docs/collector/).
2. **SLO:** a target and window, for example 99.9% over 30 days, and the resulting error budget.
3. **Burn-rate alerts:** follow the SRE workbook's multiwindow pattern: page at 14.4× burn over 1 hour (2% of budget) and 6× over 6 hours (5%); open a ticket at 1× over 3 days (10%) ([SRE workbook](https://sre.google/workbook/alerting-on-slos/)).
4. **Routing:** [Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/) groups, de-duplicates and routes to Slack using `slack_configs` ([configuration](https://prometheus.io/docs/alerting/latest/configuration/)). Pages and tickets go to different destinations.
5. **Runbook link:** every alert carries what it means, the dashboard link and the first steps.

**Security requirements**

- The Slack webhook URL is a secret: store it in a secret manager, never in the repository.
- Prometheus and Alertmanager UIs are not exposed publicly.
- Telemetry must not carry personal data in labels.

**Failure scenarios to handle**

- The Collector or Prometheus is down, so alerts silently stop. Add a "watchdog" alert that always fires, so that its absence is noticed.
- High-cardinality labels greatly increase Prometheus memory use.
- Alerts flap or send duplicate pages.
- The webhook is revoked or the channel is renamed.
- The SLO is too strict (constant pages) or too loose (missed incidents).

**Troubleshooting path**

```
Is the service emitting telemetry?
↓
Is the Collector receiving and exporting it?
↓
Is Prometheus scraping and recording the SLI?
↓
Did the burn-rate rule evaluate to firing?
↓
Did Alertmanager route it (or was it silenced or grouped)?
↓
Did Slack receive it?
```

**Learning objectives**

- SLIs, SLOs and error budgets
- Burn-rate alerting
- OpenTelemetry
- Prometheus recording and alert rules
- Alert routing
- Alert fatigue and runbooks

---

## 3. Infrastructure drift detection and policy guardrails

- **BUILD:** Terraform → scheduled GitHub Actions plan → policy checks (Checkov or Conftest) → PR comment and Slack
- **FOCUS:** infrastructure as code, configuration drift, policy as code
- **BOUNDARY:** detect and report only; no automatic apply
- **DURATION AND COST:** 12 weeks; a sandbox AWS account, mostly free-tier resources
- **DIFFICULTY:** Beginner to intermediate; **SKILLS TO START:** Terraform (HCL), AWS IAM, S3 and VPC basics, GitHub Actions

**Project outcome**

Catch infrastructure that no longer matches its code, and changes that break security policy, before anyone is surprised in production.

**What the intern will build**

```
Terraform code in Git
↓
Nightly GitHub Actions job (OIDC to AWS)
↓
terraform plan -detailed-exitcode
↓
Exit code 2 = drift found
↓
Policy checks on the plan (Checkov / Conftest)
↓
Report: PR comment + Slack #infra-drift
```

**Functional requirements**

1. **Baseline:** a small Terraform stack (VPC, S3 bucket, IAM role) with remote state and state locking.
2. **Drift detection:** a scheduled `terraform plan -detailed-exitcode`, which returns a distinct exit code when changes are pending ([docs](https://developer.hashicorp.com/terraform/cli/commands/plan)); summarize what drifted.
3. **Policy as code:** check every plan with [Checkov](https://www.checkov.io/) or [Conftest](https://www.conftest.dev/) (Open Policy Agent), for example: no public S3 buckets, encryption required, no wildcard IAM actions.
4. **PR gate:** policy failures block merging; drift opens an issue or Slack message with the diff.
5. **Simulate:** change a resource by hand in the console and show the job catching it.

**Security requirements**

- CI reaches AWS with OIDC and a read-only plan role; only humans apply.
- Remote state is encrypted and access-controlled, since it can contain secrets.
- Plan output posted to Slack or PRs must not leak sensitive values.

**Failure scenarios to handle**

- A crashed job leaves the state lock behind.
- A provider or Terraform version change reports false drift.
- The plan role lacks permission to read some resources.
- AWS-managed defaults, rather than people, cause the drift.

**Troubleshooting path**

```
Did the scheduled job run?
↓
Did it authenticate and read state?
↓
Did plan exit 0 (clean), 1 (error) or 2 (drift)?
↓
Did the policy step run on the plan?
↓
Was the report posted?
```

**Learning objectives**

- Terraform state and locking
- Drift
- Policy as code
- Least-privilege CI roles
- Change control

---

## 4. Event-driven order pipeline with idempotent consumers

- **BUILD:** API Gateway → Amazon SQS (with dead-letter queue) → AWS Lambda → DynamoDB
- **FOCUS:** at-least-once delivery, idempotency, partial failures, dead-letter queues
- **BOUNDARY:** one producer and one consumer; no exactly-once claims
- **DURATION AND COST:** 12 weeks; within AWS free-tier limits for test traffic
- **DIFFICULTY:** Intermediate; **SKILLS TO START:** Python, AWS Lambda, SQS, DynamoDB and IAM, REST APIs

**Project outcome**

Process orders reliably even though the queue can deliver a message more than once and some messages will fail. Delivery is at-least-once, but idempotency ensures that each order is recorded only once in the database. Messages that keep failing are isolated for replay.

**What the intern will build**

```
Client POST /orders
↓
API Gateway
↓
SQS queue (visibility timeout, max receives)
↓
Lambda consumer (batch, partial batch response)
↓
Idempotency check (DynamoDB)
↓
Orders table (DynamoDB)
↓
Failed after N tries → dead-letter queue → alarm → redrive
```

**Functional requirements**

1. **Queue:** SQS with a [dead-letter queue](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html), a chosen max-receive count and a visibility timeout matched to processing time.
2. **Partial batch failures:** the Lambda returns only failed message IDs using `ReportBatchItemFailures`, so successful messages in a batch are not retried ([docs](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html)).
3. **Idempotency:** a request ID per order; use [Powertools idempotency](https://docs.powertools.aws.dev/lambda/python/latest/utilities/idempotency/) with a DynamoDB table so that duplicate messages do not create duplicate orders.
4. **Redrive:** a documented, tested procedure to replay messages from the dead-letter queue (DLQ) after a fix.
5. **Load test:** send duplicates, malformed messages and bursts, and show that the order count is correct.

**Security requirements**

- Separate IAM roles: the API may only send to the queue; the consumer may only read the queue and write its tables.
- Encrypt the queue and tables at rest.
- Validate input at the API, so that malformed payloads never reach the consumer.

**Failure scenarios to handle**

- A visibility timeout shorter than the processing time causes double processing.
- Without partial batch responses, one message that always fails causes the whole batch to be retried.
- The DLQ fills silently, so add an alarm on its depth.
- The idempotency record expires before a late duplicate arrives.
- Downstream throttling causes retries and a growing backlog.

**Troubleshooting path**

```
Did the API accept the request?
↓
Is the message in the queue (age, depth)?
↓
Did Lambda receive and process the batch?
↓
Was it a duplicate (idempotency hit)?
↓
Did it fail and retry, or land in the DLQ?
↓
Is the order in the table exactly once?
```

**Learning objectives**

- Delivery semantics (at-least-once compared with exactly-once)
- Idempotency keys
- Back-pressure
- Dead-letter queues and redrive
- Serverless IAM
- Load testing

---

## 5. Chaos experiments with automatic stop conditions

- **BUILD:** AWS Fault Injection Service → service across several Availability Zones (AZs) on ECS or EC2 → CloudWatch alarms as stop conditions → game-day report
- **FOCUS:** resilience testing, failure modes, safe experimentation
- **BOUNDARY:** a sandbox environment only; never production
- **DURATION AND COST:** 12 weeks; a small multi-AZ sandbox (a few dollars a day while running)
- **DIFFICULTY:** Intermediate; **SKILLS TO START:** AWS EC2/ECS, load balancers, CloudWatch and IAM, Linux, networking

**Project outcome**

Show with evidence, rather than assume, that a service survives the failures it was designed for. Each experiment states a hypothesis, injects a fault, and stops itself automatically if users are affected.

**What the intern will build**

```
Hypothesis: "losing one AZ keeps 99th-percentile (p99) latency under X"
↓
AWS FIS experiment template (targets, actions)
↓
Fault injected (stop instances, add latency, throttle API)
↓
CloudWatch alarm watches the SLO
↓
Alarm fires → FIS stop condition halts the experiment
↓
Findings + fixes + re-run
```

**Functional requirements**

1. **Service:** a small web service across two Availability Zones behind a load balancer.
2. **Experiments:** at least three with [AWS FIS](https://docs.aws.amazon.com/fis/latest/userguide/what-is.html): instance loss in one AZ, injected latency, and a dependency failure.
3. **Stop conditions:** each experiment is bound to a CloudWatch alarm. FIS stops the experiment when the alarm triggers, and a stopped experiment cannot be resumed ([docs](https://docs.aws.amazon.com/fis/latest/userguide/stop-conditions.html)).
4. **Hypotheses and results:** a written hypothesis per experiment, the measured outcome, and the fix for every failed hypothesis.
5. **Game day:** a planned exercise in which a teammate acts as the on-call engineer and follows the runbook.

**Security requirements**

- The FIS role can act only on resources with an experiment tag, in the sandbox account.
- Who may start an experiment is restricted and logged.
- No experiment targets resources without the tag.

**Failure scenarios to handle**

- The stop-condition alarm is misconfigured and never fires.
- The experiment targets more resources than intended.
- Auto Scaling replaces instances too slowly to meet the hypothesis.
- Health checks are too lenient, so a failed AZ still receives traffic.

**Troubleshooting path**

```
Did the experiment start with the right targets?
↓
Was the fault actually injected?
↓
Did the alarm see the impact?
↓
Did the stop condition halt it?
↓
Did the service recover, and how fast?
```

**Learning objectives**

- Resilience engineering
- Blast radius
- Multi-AZ design
- Health checks and Auto Scaling
- Safe experimentation
- Post-incident write-ups

---

## 6. Raft-replicated key-value store with linearizability testing

- **BUILD:** a Go key-value service → Raft consensus across 3–5 nodes → fault injection (crashes, partitions) → Porcupine linearizability checker
- **FOCUS:** distributed consensus, replication, correctness under failure
- **BOUNDARY:** a single Raft group; no sharding or production deployment
- **DURATION AND COST:** 12 weeks; free, runs on a laptop
- **DIFFICULTY:** Advanced; **SKILLS TO START:** Go concurrency, Raft consensus, RPC, testing

**Project outcome**

Build a replicated key-value store that stays correct when nodes crash or the network is partitioned. Every test run's history is checked automatically for linearizability.

**What the intern will build**

```
Client Put / Get / Append
↓
Leader node (Raft)
↓
Log replication to followers
↓
Commit on majority → apply to state machine
↓
Fault injector: crash, restart, partition, drop and delay messages
↓
Operation history → Porcupine linearizability check
```

**Functional requirements**

1. **Raft:** leader election, log replication and persistence, following the [Raft paper](https://raft.github.io/raft.pdf); log compaction with snapshots as a stretch goal.
2. **Key-value service:** Put, Get and Append on top of the Raft log, with duplicate-request detection so retried client requests apply once.
3. **Fault injection:** a test harness that crashes nodes, partitions the network, and drops, delays and reorders messages.
4. **Correctness:** record every operation's start, end and result, and check the history with [Porcupine](https://github.com/anishathalye/porcupine), a linearizability checker.
5. **Reference:** use the structure of MIT 6.5840's Raft and KV labs ([course](https://pdos.csail.mit.edu/6.824/)), without copying solutions.

**Security requirements**

- Nodes authenticate each other (mutual TLS) in any networked demo.
- Clients cannot write to the log except through the leader's API.

**Failure scenarios to handle**

- Split brain: two leaders in one term must be impossible.
- A slow follower falls far behind and needs a snapshot.
- A client retry after a timeout must not be applied twice.
- Repeated leader elections occur on an unstable network.
- A write is acknowledged before it reaches the disk, and is then lost in a crash.

**Troubleshooting path**

```
Is there exactly one leader for the current term?
↓
Are followers' logs consistent with the leader's?
↓
Is the commit index advancing on a majority?
↓
Are committed entries applied in order?
↓
Does Porcupine accept the history?
↓
If not: which operations form the violation?
```

**Learning objectives**

- Consensus and quorums
- Replicated logs
- Linearizability
- Failure models (crash, partition)
- Deterministic testing
- Go concurrency

---

## Sources

Every link was opened and checked on 2026-10-31. LinkedIn postings were read through LinkedIn's public job pages.

- **India postings:** [Cardinal Health](https://in.linkedin.com/jobs/view/4482527626) · [Saviynt](https://in.linkedin.com/jobs/view/4481537300) · [JumpCloud](https://in.linkedin.com/jobs/view/4473121141) · [HCLTech](https://careers.hcltech.com/job/Senior-SRE-Technical-Specialist/1363673155/) · [Newfold Digital](https://in.linkedin.com/jobs/view/4469258161) · [Netomi](https://in.linkedin.com/jobs/view/4476029281) · [Zensar](https://in.linkedin.com/jobs/view/4479361205) · [UST](https://in.linkedin.com/jobs/view/4473615766) · [Ciroos](https://in.linkedin.com/jobs/view/4461086955) · [eBay](https://in.linkedin.com/jobs/view/4465973670) · [Zadara](https://in.linkedin.com/jobs/view/4398505846)
- **Practices:** [SRE book: embracing risk](https://sre.google/sre-book/embracing-risk/) · [SRE book: eliminating toil](https://sre.google/sre-book/eliminating-toil/) · [SRE book: postmortem culture](https://sre.google/sre-book/postmortem-culture/) · [Principles of Chaos Engineering](https://principlesofchaos.org/) · [CNCF platforms white paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/) · [DORA 2025 announcement](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report) · [DORA 2025 summary](https://blog.google/technology/developers/dora-report-2025/)
- **Delivery and reliability practice:** [DORA four keys](https://dora.dev/guides/dora-metrics-four-keys/) · [SRE workbook: alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) · [Okta SRE intern, Summer 2026](https://builtin.com/job/okta-site-reliability-engineer-intern-summer-2026-application-ripplematch/7785234)
- **CI/CD and GitOps:** [GitHub OIDC with AWS](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services) · [configure-aws-credentials](https://github.com/aws-actions/configure-aws-credentials) · [Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html) · [Argo CD](https://argo-cd.readthedocs.io/en/stable/) · [Argo Rollouts](https://argoproj.github.io/argo-rollouts/) · [kind](https://kind.sigs.k8s.io/)
- **Observability:** [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) · [Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/) · [Alertmanager configuration](https://prometheus.io/docs/alerting/latest/configuration/)
- **Infrastructure as code:** [terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan) · [Checkov](https://www.checkov.io/) · [Conftest](https://www.conftest.dev/)
- **Event-driven AWS:** [SQS dead-letter queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) · [Lambda SQS error handling](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html) · [Powertools idempotency](https://docs.powertools.aws.dev/lambda/python/latest/utilities/idempotency/)
- **Resilience:** [AWS FIS](https://docs.aws.amazon.com/fis/latest/userguide/what-is.html) · [FIS stop conditions](https://docs.aws.amazon.com/fis/latest/userguide/stop-conditions.html)
- **Distributed systems:** [Raft paper](https://raft.github.io/raft.pdf) · [Porcupine](https://github.com/anishathalye/porcupine) · [MIT 6.5840](https://pdos.csail.mit.edu/6.824/)
