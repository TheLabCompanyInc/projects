# GPU sharing on Kubernetes for AI inference

**12 weeks · one GPU on a Linux machine (GeForce RTX, 8 GB or more) or a cloud GPU.** Most inference services do not need a whole GPU, so clusters share one GPU between several workloads. Kubernetes now hands out GPUs through dynamic resource allocation (DRA), and NVIDIA's DRA driver supports sharing them by time-slicing, by MPS (several processes running on the GPU at once), and by MIG (hardware partitions). Fix bugs in GPU sharing in the DRA driver, and measure how much co-located inference services slow each other down under each sharing method. Two tracks: an open-source track in NVIDIA's DRA driver and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Go, Kubernetes basics (pods, deployments), Docker, Python, Linux.

**Why it is worth solving.** GPUs are the most expensive part of an AI cluster, and an inference service that holds a whole GPU while using a fraction of it wastes money. Kubernetes made DRA generally available in v1.34 as the standard way to request devices such as GPUs ([Kubernetes blog](https://kubernetes.io/blog/2025/09/01/kubernetes-v1-34-dra-updates/)), and NVIDIA's [DRA driver](https://github.com/NVIDIA/k8s-dra-driver-gpu) is where GPU sharing for it is being built. Sharing is a trade-off: time-slicing gives no memory or fault isolation, MPS runs tenants at the same time but needs limits to stop one starving another, and MIG isolates in hardware but only on data-center GPUs. NVIDIA hires new graduates for this work, in "Accelerated Kubernetes Performance and Scale" ([posting](https://jobs.anitab.org/companies/nvidia/jobs/86821570-systems-software-engineer-accelerated-kubernetes-performance-and-scale-new-college-grad-2026)).

**What students learn (technical)**

- How Kubernetes allocates devices with DRA: ResourceClaims, DeviceClasses, ResourceSlices and the kubelet plugin that prepares a device for a pod ([DRA](https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/))
- GPU sharing methods and what each isolates: time-slicing, [MPS](https://docs.nvidia.com/deploy/mps/index.html) and [MIG](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/)
- Consumable capacity: requesting part of a GPU's memory or compute, and enforcing that limit
- Device life cycle and cleanup: preparing and unpreparing devices, and what goes wrong after a crash or restart
- GPU telemetry with [DCGM exporter](https://github.com/NVIDIA/dcgm-exporter) and Prometheus, and metering GPU use per tenant
- Measuring LLM inference: time to first token, time per output token, throughput, and interference between co-located services

**Track A: open source (NVIDIA DRA driver)**

- *Work area, not a fixed issue list.* The DRA driver is growing: issues and pull requests not written by bots went from 155 (May–Jul 2026) to 268 (Aug–Oct), and issues alone from 48 to 108. 47 open issues filed since May had no assignee on 2026-11-21. Pick issues in week 1.
- *Example open, unassigned issues (2026-11-21):* [#1629 time-slice reset fails the claim on GPUs that report it as not supported](https://github.com/NVIDIA/k8s-dra-driver-gpu/issues/1629) · [#1609 enforce the allocated GPU memory fraction for shared devices](https://github.com/NVIDIA/k8s-dra-driver-gpu/issues/1609) · [#1572 a memory-only claim consumes the GPU's compute in full under consumable capacity](https://github.com/NVIDIA/k8s-dra-driver-gpu/issues/1572) · [#1627 MPS control daemon is never torn down for claims prepared before MPS was disabled](https://github.com/NVIDIA/k8s-dra-driver-gpu/issues/1627) · [#1559 MPS control daemon never becomes ready in the production image](https://github.com/NVIDIA/k8s-dra-driver-gpu/issues/1559)
- *Work:* reproduce two or three sharing bugs on your GPU, fix them with tests, and measure sharing behaviour before and after.
- *Deliverables:* merged fixes with tests; before-and-after measurements.

**Track B: self-contained**

- On a single-node cluster, serve two to four small open models with [vLLM](https://github.com/vllm-project/vllm) on one GPU, shared through the DRA driver by time-slicing and by MPS (and by MIG if you have a data-center GPU).
- Load each service with [inference-perf](https://github.com/kubernetes-sigs/inference-perf), measure how much each tenant slows the others down, and build per-tenant GPU metering from DCGM metrics checked against measured use.
- *Deliverables:* the setup and scripts; a report on latency, throughput, interference and metering accuracy for each sharing method.

**Timeline**

1. Weeks 1–2: set up Kubernetes with the GPU, the DRA driver and DCGM metrics; serve one model; land one small fix or test.
2. Weeks 3–4: run inference-perf for one tenant to get a baseline; reproduce chosen issues (Track A) or set up time-slicing and MPS sharing (Track B).
3. Weeks 5–9: fix the issues with tests (Track A) or run the multi-tenant experiments and build metering (Track B).
4. Weeks 10–11: measure every sharing method under steady and bursty load.
5. Week 12: respond to review; write up.

**Industry benchmark.** [inference-perf](https://github.com/kubernetes-sigs/inference-perf), the Kubernetes project's benchmark for generative-AI inference, reporting time to first token, time per output token and throughput for each tenant against a single-tenant baseline; the DRA driver's own end-to-end tests passing on the changes.

**Team.** One student owns the cluster and GPU drivers, one the fixes or the sharing setup, and one benchmarking and metering. About 12–15 hours a week each.

**Who's hiring**

- *US:* [NVIDIA](https://jobs.anitab.org/companies/nvidia/jobs/86821570-systems-software-engineer-accelerated-kubernetes-performance-and-scale-new-college-grad-2026)
- *India:* [Zscaler](https://job-boards.greenhouse.io/zscaler/jobs/5278563007)
- *Indian startups in this area:* [Neysa](https://entrackr.com/news/gen-ai-startup-neysa-turns-unicorn-after-blackstone-led-12-bn-funding-11109995), [Yotta](https://inc42.com/features/how-yotta-is-building-its-ai-infra-playbook-to-serve-global-enterprises/), [TrueFoundry](https://wellfound.com/company/truefoundry), [Sarvam AI](https://www.sarvam.ai/careers)
- *Job listings, November 2026:* Kubernetes: US 10,104, India 22,948; GPU cluster: US 70, India up to 3,172; distributed systems: US 5,617, India up to 29,100 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: CUDA and GPU 1.8% → 2.7% and LLM inference 1.5% → 2.6% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for Kubernetes platform roles on GPU and AI workloads, at GPU clouds and AI companies. Barrier: medium.
