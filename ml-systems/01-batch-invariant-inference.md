# Batch-invariant, replayable inference

**12 weeks · one NVIDIA GPU (gaming RTX card or cloud).** Find and fix the places where an LLM server gives different answers to the same request depending on what else is in the batch. Two tracks: an open-source track in vLLM and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, PyTorch, pytest, reading CUDA or Triton kernels.

**Why it is worth solving.** Thinking Machines sent 1,000 identical requests at temperature 0 and got 80 different outputs, because kernel results change with batch size ([blog](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)). Reinforcement learning needs the serving engine to reproduce the training-time answer exactly ([vLLM × RL roadmap](https://github.com/vllm-project/vllm/issues/58990)), and evaluations and debugging need replayable outputs. vLLM's [batch-invariant mode](https://docs.vllm.ai/en/latest/features/batch_invariance/) is still beta and slower than the default.

**What students learn (technical)**

- Why floating-point reductions depend on order, and how matmul and attention kernels change their split strategy (split-K, split-KV) with batch size
- How FlashAttention 2 and 3 schedule work, and how chunked prefill and mixed batches change which kernel runs
- CUDA graph capture and replay, and torch.compile tracing and Inductor code generation
- Serving-engine internals: continuous batching, paged KV cache, prefix caching, KV offloading, speculative decoding's verify step
- Bisecting a numeric difference to one kernel; differential and property-based testing; deterministic replay
- Measuring the throughput cost of a correctness guarantee

**Track A: open source (vLLM)**

- *Work area, not a fixed issue list.* Batch invariance is a growing area: vLLM issues mentioning it went from 18 in August 2026 to 29 in October, and pull requests from 48 to 212. Pick issues in week 1; if the examples below close, similar ones keep opening.
- *Example issues (2026-11-21):* [#51902 FA3 on H100](https://github.com/vllm-project/vllm/issues/51902) · [#39096 torch.compile and CUDA graphs](https://github.com/vllm-project/vllm/issues/39096) · [#54506 speculative decoding](https://github.com/vllm-project/vllm/issues/54506) · [#58263 KV offloading](https://github.com/vllm-project/vllm/issues/58263) · [#66232 quantized kernel non-deterministic across processes](https://github.com/vllm-project/vllm/issues/66232)
- *Timeline:*
  1. Weeks 1–2: build vLLM, reproduce the nondeterminism on a small model, pick issues.
  2. Weeks 3–4: build a replay tool that varies batch size, prefix-cache state, speculative decoding and KV offloading.
  3. Weeks 5–7: write property tests ([Hypothesis](https://github.com/HypothesisWorks/hypothesis)); trace each failure to a kernel or code path.
  4. Weeks 8–10: fix two or three gaps upstream, each with a regression test.
  5. Weeks 11–12: add the tests to CI, run the benchmark, write up.
- *Deliverables:* the replay tool and a coverage matrix of which features keep outputs identical (the core result); merged fixes.

**Track B: self-contained**

- Implement batch-invariant RMSNorm, matrix multiply and attention in Triton, following Thinking Machines' [batch_invariant_ops](https://github.com/thinking-machines-lab/batch_invariant_ops).
- Run the same replay tool against three engines: vLLM, [SGLang](https://github.com/sgl-project/sglang) and [llama.cpp](https://github.com/ggml-org/llama.cpp).
- *Deliverables:* the kernels with tests; a cross-engine determinism report.

**Industry benchmark.** Unique outputs per 1,000 identical temperature-0 requests (Thinking Machines: 80 before, 1 after); throughput with and without batch-invariant mode; speed of each invariant kernel against the standard one.

**Team.** One student owns the replay tool and benchmark, one tests and traces failures, and one writes fixes or kernels. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Anthropic](https://jobs.generalcatalyst.com/companies/anthropic/jobs/92761981-performance-engineer-inference-engine), [NVIDIA](https://jobs.anitab.org/companies/nvidia/jobs/96834490-deep-learning-software-engineer-tensorrt-performance-new-college-grad-2027)
- *India:* [Sarvam AI](https://www.sarvam.ai/careers), [Simplismart](https://wellfound.com/jobs/3650842-machine-learning-engineer)
- *Indian startups in this area:* [TrueFoundry](https://wellfound.com/company/truefoundry), [Deccan AI](https://india.entrepreneur.com/news-and-trends/deccan-ai-bags-usd-25-mn-in-series-a-round-led-by-a91/503689), [Pramaana Labs](https://siliconangle.com/2026/06/17/pramaana-labs-raises-27m-make-ai-prove-answers/), [Turiyam.ai](https://inc42.com/?p=550881)
- *Job listings, November 2026:* vLLM: US 292, India 252; PyTorch: US 1,948, India 31,125 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: LLM inference 1.5% → 2.6% and CUDA and GPU 1.8% → 2.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** A cross-engine determinism study (vLLM, SGLang, llama.cpp) with the measured cost of batch invariance is a new, publishable measurement; target an ML-systems workshop at NeurIPS, ICML or MLSys.

**Job fit.** High for inference and RL-infrastructure roles. Barrier: medium (Python, plus reading GPU kernels).
