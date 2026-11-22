# Roofline observability per forward pass

**12 weeks · laptop and one gaming GPU (or a few cloud GPU hours).** Measure how close each step of LLM inference comes to the GPU's limits on compute and memory bandwidth, check how accurate the usual estimates are, and use the result to explain one real bottleneck. Two tracks: an open-source track in vLLM and a self-contained profiler track, which is the core of the project.

**Difficulty: Intermediate**

**Skills to start:** Python, PyTorch, basic linear algebra, reading a GPU profiler's output.

**Why it is worth solving.** Every inference team asks the same question: is this step limited by compute or by memory, and how far is it from the limit? The roofline model answers it ([LLM Inference Unveiled, arXiv 2402.16363](https://arxiv.org/abs/2402.16363)). vLLM estimates model FLOPs utilization (MFU) analytically ([`perf.py`](https://github.com/vllm-project/vllm/blob/main/vllm/v1/metrics/perf.py)), but estimates are only useful if they match what the hardware measures.

**What students learn (technical)**

- The roofline model and arithmetic intensity (FLOPs per byte moved)
- FLOP and byte counts for attention, MLP and mixture-of-experts layers, with and without quantized weights
- Why prefill is usually compute-bound and decode memory-bound, and how batching moves a step along the roofline
- Measuring achieved FLOP/s and bandwidth with the PyTorch profiler and Nsight Compute
- Where analytic estimates go wrong: fused kernels, caches, padding and quantization

**Track A: open source (vLLM)**

- *Work area.* vLLM's analytic MFU estimator and its forward-pass metrics. Activity has slowed from 2026's first half, so treat this as a smaller follow-on to Track B and pick items in week 1.
- *Example open items (2026-11-21):* [#38760 per-iteration forward-pass metrics RFC](https://github.com/vllm-project/vllm/issues/38760) · [PR #52061 export forward-pass metrics](https://github.com/vllm-project/vllm/pull/52061) (open) · [PR #65143 weight bytes for quantized models in MFU](https://github.com/vllm-project/vllm/pull/65143) (open).
- *Work:* validate vLLM's estimator against Track B's measurements and fix the gaps found, for example in quantized, mixture-of-experts or hybrid-attention models.

**Track B: self-contained (the core)**

- Build a roofline profiler for any PyTorch LLM: for each operator, compute expected FLOPs and bytes, measure achieved FLOP/s and bandwidth, and plot it against the GPU's roofline.
- Validate the measurements against Nsight Compute on sample steps.
- Produce roofline reports for prefill-heavy, decode-heavy and mixed workloads on two models (one dense, one mixture-of-experts).
- *Deliverables:* the profiler with tests; roofline reports; estimated against measured error per operator.

**Timeline**

1. Weeks 1–2: FLOP and byte formulas for attention, MLP and mixture-of-experts; set up the profiler and Nsight Compute.
2. Weeks 3–6: build the profiler; validate it against Nsight Compute.
3. Weeks 7–9: roofline reports for the three workloads and two models.
4. Weeks 10–11: compare vLLM's estimator with the measurements; fix one gap upstream; explain one real bottleneck.
5. Week 12: write up.

**Industry benchmark.** Nsight Compute measurements as ground truth; estimated against measured FLOP/s and bandwidth error per operator; achieved fraction of the GPU's published peak.

**Team.** One student owns the cost model, one the profiler and validation, and one the reports and upstream work. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Anthropic](https://jobs.generalcatalyst.com/companies/anthropic/jobs/92761981-performance-engineer-inference-engine), [NVIDIA](https://jobs.anitab.org/companies/nvidia/jobs/96834490-deep-learning-software-engineer-tensorrt-performance-new-college-grad-2027)
- *India:* [Sarvam AI](https://www.sarvam.ai/careers), [Simplismart](https://wellfound.com/jobs/3650842-machine-learning-engineer), [Tsavorite Scalable Intelligence](https://freehire.me/jobs/system-runtime-engineer-tsavorite-scalable-intelligence-wvetnrva)
- *Indian startups in this area:* [Agrani Labs](https://yourstory.com/ai-story/semiconductor-startup-agrani-labs-raises-8m-in-seed-funding-round-led-by-peak-xv), [Turiyam.ai](https://inc42.com/?p=550881)
- *Job listings, November 2026:* vLLM: US 292, India 252; PyTorch: US 1,948, India 31,125 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: LLM inference 1.5% → 2.6% and CUDA and GPU 1.8% → 2.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for inference-performance roles; it trains the reasoning that inference interviews test. Barrier: medium.
