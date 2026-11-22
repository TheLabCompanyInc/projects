# Low-bit KV cache: accuracy and recommended configurations

**6 months · one gaming GPU (RTX 40 or 50 series) or a cloud GPU.** An LLM server stores every request's attention keys and values (the KV cache), and that memory limits how many requests and how much context a GPU can handle. Storing the cache in 4 bits (FP4) instead of 16 roughly quarters that memory, but can hurt accuracy. Measure where low-bit caches lose accuracy, recover it, and publish recommended settings. Two tracks: an open-source track in vLLM and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Python, PyTorch, Triton or CUDA basics, numerical formats (floating point), running LLM benchmarks.

**Why it is worth solving.** vLLM's Q4 2026 roadmap asks for "production FP4 and lower-bit KV caches: publish accuracy evaluations and recommended configurations for priority models", and lists FP4 with rotations as a research direction ([#61024](https://github.com/vllm-project/vllm/issues/61024)). vLLM now supports FP4 KV caches on consumer RTX GPUs as well as data-centre ones ([PR #46963](https://github.com/vllm-project/vllm/pull/46963), merged October 2026), so the work fits a gaming GPU. The methods build on [KIVI](https://arxiv.org/abs/2402.02750), [KVQuant](https://arxiv.org/abs/2401.18079) and [QuaRot](https://arxiv.org/abs/2404.00456).

**What students learn (technical)**

- Number formats for low-bit inference: FP8 (E4M3), NVFP4 and MXFP4 with block scales, INT4 and INT2
- Why keys and values quantize differently: outlier channels in keys, per-channel against per-token scaling
- Rotations (Hadamard transforms) that spread outliers out before quantizing
- How attention kernels read a quantized, paged KV cache, and what that costs in speed
- Long-context evaluation: how accuracy falls with context length, and which layers and heads are most sensitive
- Trading memory, throughput and accuracy at realistic concurrency

**Track A: open source (vLLM)**

- *Work area, not a fixed issue list.* FP4 KV-cache work is growing: vLLM items mentioning "NVFP4 KV" went from 202 (May–Jul 2026) to 373 (Aug–Oct). Pick issues in week 1.
- *Example open items (2026-11-21):* the roadmap item above; [#61225 NVFP4 KV cache corrupt under one memory layout](https://github.com/vllm-project/vllm/issues/61225) · [#63605 NVFP4 KV cache with attention sinks](https://github.com/vllm-project/vllm/issues/63605) · [#68523 a model with FP8 KV cache does not start on B300](https://github.com/vllm-project/vllm/issues/68523).
- *Work:* run the published accuracy evaluation for priority models; contribute recommended configurations; fix bugs found along the way; try rotations to recover accuracy.
- *Deliverables:* a public accuracy report and recommended configurations in vLLM; merged fixes.

**Track B: self-contained**

- Implement KV-cache quantization yourself on a small open model in PyTorch and Triton: FP8, FP4 with block scales, KIVI-style INT2 and INT4 (per-channel keys, per-token values), each with and without a Hadamard rotation.
- Measure accuracy against context length and find the most sensitive layers and heads.
- *Deliverables:* the quantization code with tests; an accuracy, memory and speed report per method.

**Timeline**

1. Month 1: reproduce FP8 and FP4 KV-cache results; build the evaluation suite.
2. Month 2: measure accuracy across context lengths; find sensitive layers and heads.
3. Month 3: recover accuracy with rotations or per-head scaling.
4. Month 4: measure throughput and memory at realistic concurrency.
5. Month 5: publish configurations upstream (Track A) or extend to a second model family (Track B).
6. Month 6: write up as a paper draft.

**Industry benchmark.** Long-context accuracy on [RULER](https://github.com/NVIDIA/RULER) and standard tasks in [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness), against the 16-bit cache; comparison with the accuracy reported by KIVI, KVQuant and QuaRot; memory per request and throughput with [`vllm bench serve`](https://docs.vllm.ai/en/latest/cli/bench/serve.html).

**Team.** One student owns evaluation, one quantization and kernels, and one accuracy recovery. About 15–20 hours a week each.

**Who's hiring**

- *US:* [NVIDIA](https://jobs.anitab.org/companies/nvidia/jobs/96834490-deep-learning-software-engineer-tensorrt-performance-new-college-grad-2027)
- *India:* [Sarvam AI](https://www.sarvam.ai/careers), [Simplismart](https://wellfound.com/jobs/3650842-machine-learning-engineer)
- *Indian startups in this area:* [Agrani Labs](https://yourstory.com/ai-story/semiconductor-startup-agrani-labs-raises-8m-in-seed-funding-round-led-by-peak-xv), [Turiyam.ai](https://inc42.com/?p=550881), [HrdWyr](https://inc42.com/buzz/semiconductor-startup-hrdwyr-raises-13-mn-to-build-ai-native-chips/)
- *Job listings, November 2026:* vLLM: US 292, India 252; quantization: US 318, India 352 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: LLM inference 1.5% → 2.6% and CUDA and GPU 1.8% → 2.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** vLLM's roadmap asks for exactly this evaluation. A systematic study of low-bit KV-cache accuracy across formats, models and context lengths, with rotations and consumer-GPU measurements, is a publishable result.

**Job fit.** Very high for inference, quantization and kernel roles. Barrier: high.
