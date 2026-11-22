# Event-driven pipeline with idempotent consumers: exactly-once effects on an at-least-once stream

**12 weeks · laptop; a free-tier cloud account is optional.** Event-driven systems pass work between services as messages on a stream or queue. The broker delivers each message at least once, so a consumer can see the same order twice after a crash, a timeout or a lost acknowledgement. The goal is that every order still takes effect exactly once in the database, and that messages which keep failing are set aside for replay. Build an order pipeline on NATS JetStream, an open-source, cloud-agnostic streaming server, with deduplicated publishing, explicit acknowledgements, idempotent consumers and a dead-letter path, and prove under fault injection that no order is lost or applied twice. Two tracks: an open-source track in NATS and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python or Go, REST APIs, SQL and transactions, Docker; Go is needed for Track A.

**Why it is worth solving.** Every major broker delivers at least once and leaves exactly-once effects to the application. NATS JetStream drops a repeated publish that carries the same `Nats-Msg-Id` ([publishing](https://docs.nats.io/learn/jetstream/advanced-publishing)) and offers a double ack that waits for the server to record the acknowledgement ([delivery and acknowledgment](https://docs.nats.io/learn/jetstream/delivery-and-acknowledgment)). Kafka has idempotent and transactional producers ([Kafka design](https://kafka.apache.org/44/design/design/)). On AWS, SQS with Lambda retries whole batches unless the function reports partial failures ([docs](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html)), and Powertools adds an idempotency layer ([Powertools idempotency](https://docs.powertools.aws.dev/lambda/python/latest/utilities/idempotency/)). Payment APIs use idempotency keys for the same reason ([Stripe](https://docs.stripe.com/api/idempotent_requests)). The guarantees are easy to get wrong: Jepsen found that NATS JetStream 2.12.1 could lose acknowledged writes under some crash and corruption faults, in part because it flushed to disk every two minutes rather than before acknowledging ([Jepsen, 2025-12-08](https://jepsen.io/analyses/nats-2.12.1)). AI agents now run on the same streams. Apache Flink Agents, an agent framework built on Flink, warns that after a failure "recovery may execute it again" for an external call whose outcome was not yet saved, and tells users to rely on "the service's idempotency support" ([Flink Agents consistency](https://nightlies.apache.org/flink/flink-agents-docs-main/docs/operations/consistency/)). An agent that sends an email or moves money twice has the same bug as a pipeline that records an order twice.

**What students learn (technical)**

- Delivery semantics: at-most-once, at-least-once and effectively-once, and why exactly-once delivery is not available across a network
- Acknowledgements, ack wait, redelivery, maximum deliveries and back-off, and what a lost ack does ([acknowledgment](https://docs.nats.io/learn/jetstream/acknowledgment))
- Idempotency keys and deduplication windows on the producer, and an idempotency table written in the same database transaction as the effect
- The transactional outbox: writing an event and a database change atomically ([pattern](https://microservices.io/patterns/data/transactional-outbox.html))
- Dead-letter handling, poison messages and safe replay after a fix
- Event envelopes and schemas with [CloudEvents](https://github.com/cloudevents/spec), so producers and consumers can change independently
- Fault injection and history checking: crashing consumers and the broker, and checking that every order appears exactly once ([Jepsen](https://jepsen.io/analyses/nats-2.12.1))

**Track A: open source (NATS server)**

- *Work area, not a fixed issue list.* NATS is growing. Issues and pull requests not written by bots went from 287 (May–Jul 2026) to 365 (Aug–Oct), and issues alone from 57 to 68. New issues arrive at 15–30 a month. On 2026-11-21, about 340 open issues had no assignee and no linked open pull request. In Aug–Oct, about 40 authors outside the NATS team had pull requests merged. NATS asks contributors to open an issue first, add tests with every fix, sign off each commit under their legal name, and write issues and reviews in their own words even when AI helped ([CONTRIBUTING](https://github.com/nats-io/nats-server/blob/main/CONTRIBUTING.md)). The issues below are examples: pick yours in week 1, comment on the issue, and check the thread for others already working on it.
- *Example open, unassigned issues (2026-11-21):* [#8821 an ack confirmed by `AckSync()` can be lost when a standalone server is killed](https://github.com/nats-io/nats-server/issues/8821) · [#8912 `num_pending` is briefly too low on a deliver-last-per-subject consumer](https://github.com/nats-io/nats-server/issues/8912) · [#8916 batch-completed and max-bytes replies overtake queued deliveries on a replicated pull consumer](https://github.com/nats-io/nats-server/issues/8916) · [#6713 per-kind ack counts in monitoring](https://github.com/nats-io/nats-server/issues/6713) · [#8793 deleting and recreating a durable consumer with the same name can lose messages](https://github.com/nats-io/nats-server/issues/8793)
- *Work:* reproduce two issues as a failing Go test, fix them, and show the effect with the Track B fault-injection harness. Each issue is about the guarantees this project relies on: acknowledgements that survive a crash, accurate pending counts, delivery order and consumer state. Maintainers are investigating #8793, so ask before starting it. A second upstream target is Powertools for AWS Lambda (Python), whose idempotency utility is used in the AWS variant of Track B; [#5620 log the idempotency key](https://github.com/aws-powertools/powertools-lambda-python/issues/5620) is open and unassigned, and the project asks for an issue before any pull request ([CONTRIBUTING](https://github.com/aws-powertools/powertools-lambda-python/blob/develop/CONTRIBUTING.md)).
- *Deliverables:* merged fixes with tests; before-and-after results from the harness.

**Track B: self-contained**

- Build the pipeline: an HTTP API that accepts orders with a client-supplied idempotency key, publishes CloudEvents to a JetStream stream with `Nats-Msg-Id`, and a durable pull consumer that writes orders to Postgres.
- Make the consumer idempotent: record the key and the order in one transaction, ack only after commit, and use a double ack where a lost ack would cause harm. Add a transactional outbox on the producer side.
- Set maximum deliveries and back-off, and route messages that keep failing to a dead-letter stream with an alert and a tested replay procedure.
- Build a fault-injection harness: send duplicates, malformed messages and bursts; kill consumers mid-batch; restart the broker; add network delay. After each run, check that every accepted order is in the table exactly once.
- Run the same consumer logic on one other platform, for example SQS and Lambda with partial batch responses and Powertools idempotency, or Kafka, and compare the guarantees.
- *Deliverables:* the pipeline and harness with tests; a report on lost and duplicate orders under each fault, throughput and p50/p99 latency, and the cost of double acks and the outbox.

**Timeline**

1. Weeks 1–2: run NATS in Docker, create a stream and a durable pull consumer, publish with `Nats-Msg-Id`; pick issues (Track A).
2. Weeks 3–4: the API, consumer and Postgres writes; reproduce the chosen issues with tests (Track A).
3. Weeks 5–7: idempotency, outbox, dead-letter stream and replay; fix issues (Track A).
4. Weeks 8–9: the fault-injection harness and the exactly-once check.
5. Weeks 10–11: the second platform and throughput and latency measurements.
6. Week 12: write up.

**Industry benchmark.** [Jepsen's NATS analysis](https://jepsen.io/analyses/nats-2.12.1) is the reference method for testing delivery guarantees: record every operation, inject crashes, pauses and network faults, and check the history for lost or duplicated writes. For performance, the [OpenMessaging Benchmark](https://github.com/openmessaging/benchmark) measures throughput and latency percentiles with drivers for NATS, Kafka, Pulsar and RabbitMQ. Report lost and duplicated orders per fault type first, then throughput and tail latency.

**Team.** One student owns the broker setup and the fault-injection harness, one the API, consumer, outbox and dead-letter path (plus the Track A fixes), and one the second platform, measurements and write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Cloudflare](https://boards.greenhouse.io/cloudflare/jobs/8401112?gh_jid=8401112), [Stripe](https://stripe.com/jobs/search?gh_jid=8127182), [Restate](https://jobs.ashbyhq.com/restate/fe90faab-5417-4034-b915-0770e2477a73)
- *India:* [Okta](https://www.okta.com/company/careers/opportunity/8266577?gh_jid=8266577), [Twilio](https://job-boards.greenhouse.io/twilio/jobs/8319434)
- *Indian startups in this area:* [Razorpay](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4746944005)
- *Job listings, November 2026:* distributed systems: US 5,617, India up to 29,100; DevOps: US 10,879, India 35,125 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: distributed systems 4.2% → 5.5% and Postgres 14.3% → 18.6% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for backend, cloud backend and distributed systems roles at entry level. Barrier: low to medium (a laptop; Go for Track A).
