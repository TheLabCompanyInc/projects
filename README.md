# Student projects

Project specifications for student teams, one file per project, numbered within each domain. Each domain folder has a README with the domain overview; PDFs are in `pdf/<domain>/`. "Released" marks the projects given out now. "College" names the college that has taken a project.

## ML systems

| # | Project | Duration | Difficulty | Released | College |
|---|---|---|---|---|---|
| 1 | [Batch-invariant, replayable inference](ml-systems/01-batch-invariant-inference.md) | 12 weeks | Intermediate | Yes |  |
| 2 | [Rust and Python frontends: differential testing and host overhead](ml-systems/02-rust-python-frontends.md) | 12 weeks | Intermediate |  |  |
| 3 | [Speculative decoding: verification and drafting](ml-systems/03-speculative-decoding.md) | 12 weeks | Advanced | Yes | BMS CoE |
| 4 | [Roofline observability per forward pass](ml-systems/04-roofline-observability.md) | 12 weeks | Intermediate | Yes |  |
| 5 | [Faster vLLM CI](ml-systems/05-faster-vllm-ci.md) | 12 weeks | Beginner | Yes |  |
| 6 | [AI-agent CI shepherd](ml-systems/06-ai-agent-ci-shepherd.md) | 12 weeks | Beginner to intermediate |  |  |
| 7 | [torch.compile graph-break fixes](ml-systems/07-torch-compile-graph-breaks.md) | 12 weeks | Intermediate |  |  |
| 8 | [Low-bit KV cache: accuracy and recommended configurations](ml-systems/08-low-bit-kv-cache.md) | 6 months | Advanced |  |  |
| 9 | [Agent-aware KV-cache tiering: eviction and prefetch](ml-systems/09-kv-offloading.md) | 6 months | Advanced |  |  |
| 10 | [Finding and fixing lowering bugs in the Triton compiler](ml-systems/10-triton-compiler.md) | 12 weeks | Intermediate |  | BMS CoE |
| 11 | [Speculative decoding for on-device LLMs (ExecuTorch)](ml-systems/11-speculative-decoding-executorch.md) | 12 weeks | Advanced |  |  |

## Distributed systems

| # | Project | Duration | Difficulty | Released | College |
|---|---|---|---|---|---|
| 1 | [Kubernetes API server storage: watch cache and consistent reads](distributed-systems/01-apiserver-storage.md) | 12 weeks | Intermediate | Yes |  |
| 2 | [Ceph data path: erasure coding, recovery and scrub](distributed-systems/02-ceph-data-path.md) | 12 weeks | Advanced |  |  |
| 3 | [Scheduling large AI jobs on Kubernetes: gang scheduling and topology-aware placement](distributed-systems/03-ai-job-scheduling.md) | 12 weeks | Intermediate |  |  |
| 4 | [CSI snapshots and Velero: correct, consistent Kubernetes backups](distributed-systems/04-csi-snapshots-velero.md) | 12 weeks | Intermediate |  |  |
| 5 | [Kubernetes node lifecycle: autoscaling and safe disruption with Karpenter](distributed-systems/05-karpenter-node-lifecycle.md) | 12 weeks | Intermediate |  |  |
| 6 | [Live migration of virtual machines in Cloud Hypervisor](distributed-systems/06-cloud-hypervisor-live-migration.md) | 12 weeks | Advanced |  |  |
| 7 | [Virtual network fault diagnosis: OVN and Open vSwitch](distributed-systems/07-ovn-virtual-network-diagnosis.md) | 12 weeks | Intermediate | Yes |  |
| 8 | [Finding consistency bugs in distributed databases: Jepsen and deterministic simulation](distributed-systems/08-dst-and-jepsen.md) | 6 months | Advanced | Yes |  |
| 9 | [Cross-cluster disaster recovery for stateful Kubernetes applications](distributed-systems/09-kubernetes-cross-cluster-dr.md) | 6 months | Advanced |  |  |
| 10 | [Reboot-free kernel updates for virtualization hosts](distributed-systems/10-live-kernel-update.md) | 6 months | Advanced | Yes |  |
| 11 | [GPU sharing on Kubernetes for AI inference](distributed-systems/11-gpu-kubernetes-inference.md) | 12 weeks | Intermediate | Yes |  |

## Robotics

| # | Project | Duration | Difficulty | Released | College |
|---|---|---|---|---|---|
| 1 | [Contact-rich insertion on a real robot: force-aware policies from two physics engines](robotics/01-contact-rich-insertion.md) | 6 months | Advanced |  |  |
| 2 | [Digital twin of a robot cell: one ROS 2 stack for simulation and the real arm, and the measured gap](robotics/02-digital-twin.md) | 12 weeks | Intermediate | Yes |  |
| 3 | [Domain randomization for contact-rich insertion: fixed, wide and automatic ranges compared in Isaac Lab](robotics/03-domain-randomization.md) | 12 weeks | Intermediate | Yes |  |
| 4 | [Differentiable actuator identification: fitting friction, damping and gains with gradients on the GPU](robotics/04-actuator-identification.md) | 12 weeks | Advanced | Yes |  |
| 5 | [Generalist assembly policy: distilling specialists into one policy for unseen parts](robotics/05-generalist-assembly-policy.md) | 6 months | Advanced |  |  |
| 6 | [Robot log analytics on the GPU: synchronizing, segmenting and triaging multimodal demonstrations with Rust and CUDA](robotics/06-contact-analytics-engine.md) | 12 weeks | Advanced |  |  |
| 7 | [Actuator models on a laptop: servo friction identification for MuJoCo on the CPU](robotics/07-actuator-models-laptop.md) | 12 weeks | Beginner to intermediate | Yes |  |

## Space systems

| # | Project | Duration | Difficulty | Released | College |
|---|---|---|---|---|---|
| 1 | [Communication link performance under tumbling: link budgets for a spinning satellite and flight software that survives the drop-outs](space/01-tumbling-comms-link.md) | 12 weeks | Intermediate | Yes |  |
| 2 | [Multi-payload power scheduling: optimal and learned schedules under battery and solar limits](space/02-payload-power-scheduling.md) | 12 weeks | Intermediate |  |  |
| 3 | [Conjunction assessment and collision-avoidance planning](space/03-conjunction-assessment.md) | 12 weeks | Advanced | Yes |  |
| 4 | [Telemetry anomaly detection for satellite operations](space/04-telemetry-anomaly-detection.md) | 12 weeks | Beginner to intermediate | Yes |  |
| 5 | [Onboard AI for Earth observation: cloud detection on a Jetson Orin Nano](space/05-onboard-ai-earth-observation.md) | 12 weeks | Intermediate |  |  |
| 6 | [Attitude determination with sensor fusion: a multiplicative EKF for a small satellite](space/06-attitude-determination.md) | 12 weeks | Intermediate |  |  |

## Agent infrastructure

| # | Project | Duration | Difficulty | Released | College |
|---|---|---|---|---|---|
| 1 | [CPU affinity and NUMA-aware placement of agent workers](agent-infra/01-numa-worker-placement.md) | 12 weeks | Intermediate |  |  |
| 2 | [Tool execution queues for AI agents: fair, loss-free dispatch to shared workers](agent-infra/02-tool-execution-queue.md) | 12 weeks | Advanced |  |  |
| 3 | [Pausing, moving and resuming long-running agents: state serialization and checkpoint/restore](agent-infra/03-agent-state-transfer.md) | 12 weeks | Beginner to intermediate | Yes |  |
| 4 | [Remote agent computer: an authenticated MCP server with isolated sandboxes](agent-infra/04-remote-agent-computer-mcp.md) | 12 weeks | Intermediate | Yes |  |
| 5 | [Micro-VM sandboxes for agents: fast start, density and snapshot restore with Firecracker](agent-infra/05-firecracker-sandboxes.md) | 12 weeks | Advanced | Yes |  |

## Data systems for AI

| # | Project | Duration | Difficulty | Released | College |
|---|---|---|---|---|---|
| 1 | [Hybrid search inside Postgres: BM25 and vector ranking with ParadeDB](data-systems/01-hybrid-search-postgres.md) | 12 weeks | Advanced |  |  |
| 2 | [Full-text and hybrid search in an embedded vector database: Lance and LanceDB](data-systems/02-lance-hybrid-search.md) | 12 weeks | Intermediate |  |  |
| 3 | [Agent memory: time-aware knowledge graphs and hybrid retrieval with Cognee](data-systems/03-agent-memory.md) | 12 weeks | Intermediate |  |  |
| 4 | [Safe database access for AI agents: MCP database tools and text-to-SQL](data-systems/04-mcp-database-tools.md) | 12 weeks | Beginner to intermediate |  |  |
| 5 | [Concurrent writes for agent databases: MVCC and transaction isolation in an SQLite-compatible engine](data-systems/05-mvcc-agent-databases.md) | 12 weeks | Advanced |  |  |

## Applied ML

| # | Project | Duration | Difficulty | Released | College |
|---|---|---|---|---|---|
| 1 | [Parsing documents for RAG: layout, tables and OCR with Docling](applied-ml/01-document-parsing-rag.md) | 12 weeks | Intermediate |  |  |
| 2 | [Retrieval models: dense, sparse, late-interaction and reranking with Sentence Transformers](applied-ml/02-retrieval-models.md) | 12 weeks | Intermediate |  |  |
| 3 | [Fixing scorer errors in LLM evaluation harnesses: answer extraction, instruction checkers and reproducible scores](applied-ml/03-eval-harness-scorers.md) | 12 weeks | Beginner to intermediate |  |  |
| 4 | [Checking that RAG evaluation metrics are valid: faithfulness and context relevance against human labels](applied-ml/04-rag-metric-validity.md) | 12 weeks | Beginner to intermediate |  |  |
| 5 | [Parameter-efficient fine-tuning: correctness of LoRA variants with PEFT](applied-ml/05-peft-lora-variants.md) | 12 weeks | Intermediate to advanced |  |  |
| 6 | [Optimizing LLM programs: prompt and few-shot optimizers with DSPy](applied-ml/06-dspy-prompt-optimization.md) | 12 weeks | Intermediate |  |  |

## Lakehouse and data platforms

| # | Project | Duration | Difficulty | Released | College |
|---|---|---|---|---|---|
| 1 | [Spark Connect client parity and observability: thin clients, plan diffs and RPC tracing](lakehouse/01-spark-connect-parity.md) | 12 weeks | Beginner to intermediate |  |  |
| 2 | [Arrow Python UDF performance in Spark: serialization, vectorized UDFs and per-call profiling](lakehouse/02-spark-arrow-python-udfs.md) | 12 weeks | Intermediate |  |  |
| 3 | [Delta Lake in Rust: commit validation, transaction log and deletion vectors](lakehouse/03-delta-kernel-rust.md) | 12 weeks | Advanced |  |  |
| 4 | [Iceberg in Rust: scan planning, file pruning, compaction and Delta interoperability](lakehouse/04-iceberg-rust-pruning.md) | 12 weeks | Intermediate to advanced |  |  |
| 5 | [Catalogs as the governance layer: managed tables, credential vending and the Iceberg REST API in Unity Catalog](lakehouse/05-unity-catalog-iceberg-rest.md) | 12 weeks | Intermediate |  |  |
| 6 | [Tracing and judging AI agents: OpenTelemetry spans and calibrated LLM judges in MLflow](lakehouse/06-mlflow-agent-tracing.md) | 12 weeks | Intermediate |  |  |
| 7 | [Serverless Postgres with separated storage and compute: WAL durability, page servers and branching](lakehouse/07-serverless-postgres-storage.md) | 12 weeks | Advanced |  |  |
| 8 | [Vectorized execution for Spark: native operators with DataFusion Comet](lakehouse/08-vectorized-spark-comet.md) | 12 weeks | Advanced |  |  |

## Formal verification

| # | Project | Duration | Difficulty | Released | College |
|---|---|---|---|---|---|
| 1 | [LLM-assisted formalization in Lean 4: stating open problems and building a small prover](formal-verification/01-lean-formalization.md) | 12 weeks | Intermediate |  |  |
| 2 | [Autoformalizing tax rules: Catala, LLM translation and the SARA cases](formal-verification/02-catala-tax-rules.md) | 12 weeks | Intermediate |  |  |
| 3 | [Model checking distributed protocols with TLA+: TLC, a replicated log and trace validation](formal-verification/03-tlaplus-model-checking.md) | 12 weeks | Beginner to intermediate |  |  |
| 4 | [Verifying Rust's standard library with Kani: contracts, proof harnesses and unsafe code](formal-verification/04-kani-rust-std.md) | 12 weeks | Intermediate |  |  |
| 5 | [Proving Rust code correct with Verus: specifications, proofs and LLM proof repair](formal-verification/05-verus-proofs.md) | 12 weeks | Advanced |  |  |

## Also in this repo

- [startups.md](startups.md): deep-tech startups with engineering teams in India, by domain
- [candidates.md](candidates.md): candidate projects for new domains (data systems for AI, formal verification), not yet reviewed
