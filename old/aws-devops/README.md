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
