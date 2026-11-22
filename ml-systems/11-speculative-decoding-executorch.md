# Speculative decoding for on-device LLMs (ExecuTorch)

**12 weeks · laptop; an Android phone or a gaming GPU helps.** ExecuTorch is PyTorch's runtime for running models on phones, laptops and edge chips, with backends for Arm, Qualcomm, MediaTek, Vulkan and others. Speculative decoding lets a small draft model guess several tokens that the main model checks in one pass, which matters most on slow devices. Make speculative decoding fast and correct in ExecuTorch. Two tracks: an open-source track in ExecuTorch and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Python, PyTorch, C++, probability.

**Why it is worth solving.** ExecuTorch is the most active project in its area: issues and pull requests went from 2,292 (May–Jul 2026) to 2,820 (Aug–Oct). Speculative decoding is being built into it now: [#24811](https://github.com/pytorch/executorch/issues/24811) (opened 2026-11-09) reports that it "loses speed to repeated per-round work", and pull requests add speculative acceptance and sampling ([#22693](https://github.com/pytorch/executorch/pull/22693), [#22697](https://github.com/pytorch/executorch/pull/22697)). The method keeps the main model's output distribution exactly ([Leviathan et al., arXiv 2211.17192](https://arxiv.org/abs/2211.17192)). India's AI-chip startups mostly build edge chips, which need exactly this on their own hardware.

**What students learn (technical)**

- How ExecuTorch exports a PyTorch model ahead of time and runs it with a small runtime ([docs](https://docs.pytorch.org/executorch/), [LLM guide](https://pytorch.org/executorch/stable/llm/getting-started.html))
- Hardware backends and delegation: how parts of a model are handed to an accelerator, including Arm's path through TOSA, an MLIR dialect
- Why rejection sampling keeps the output exact, and how to test that statistically
- Draft methods for small models (draft models, n-gram, EAGLE-style heads) and their costs on slow hardware
- KV-cache handling for accepted and rejected draft tokens, and cutting per-round overhead
- Measuring on-device speed: tokens per second, time to first token, memory

**Track A: open source (ExecuTorch)**

- *Work area, not a fixed issue list.* Speculative decoding in ExecuTorch is new and active. Pick issues in week 1; ExecuTorch also has 30 open "good first issue" items for the first weeks.
- *Example open items (2026-11-21):* [#24811 speculative decoding loses speed to repeated per-round work](https://github.com/pytorch/executorch/issues/24811) · [#19944 basic speculative decoding for Gemma 4 on CUDA](https://github.com/pytorch/executorch/issues/19944) · open pull requests for [speculative acceptance](https://github.com/pytorch/executorch/pull/22693) and [sampling orchestration](https://github.com/pytorch/executorch/pull/22697) to review and build on.
- *Work:* cut per-round overhead; add speculative decoding to a backend that lacks it; add correctness tests.
- *Deliverables:* merged changes; speedup and acceptance rate on at least one backend.

**Track B: self-contained**

- Implement speculative decoding for a small model pair on ExecuTorch's CPU backend, and compare draft methods (a small draft model, n-gram lookup and an EAGLE-style head) on a laptop and, if available, a phone.
- Test that outputs match the main model's distribution.
- *Deliverables:* the implementation with statistical tests; a report on which draft method wins on which device.

**Timeline**

1. Weeks 1–2: run an LLM with ExecuTorch on a laptop; land a "good first issue".
2. Weeks 3–5: profile speculative decoding per round; find the overheads.
3. Weeks 6–9: cut overhead or extend to a new backend (Track A), or implement and compare draft methods (Track B).
4. Weeks 10–11: benchmark on the standard suite and devices.
5. Week 12: write up.

**Industry benchmark.** [Spec-Bench](https://github.com/hemingkx/Spec-Bench), the standard benchmark for speculative decoding (from [arXiv 2401.07851](https://arxiv.org/abs/2401.07851)), for speedup and acceptance rate across tasks; tokens per second and time to first token with and without speculation on each device; [MLPerf Mobile](https://github.com/mlcommons/mobile_app_open) as the reference for on-device measurement practice.

**Team.** One student owns the runtime and backend, one the draft methods and correctness tests, and one benchmarks on devices. About 12–15 hours a week each.

**Who's hiring**

- *US:* [NVIDIA](https://jobs.anitab.org/companies/nvidia/jobs/96834490-deep-learning-software-engineer-tensorrt-performance-new-college-grad-2027)
- *India:* [InCore Semiconductors](https://builtinbengaluru.in/job/soc-integration-engineer/9899872), [Tsavorite Scalable Intelligence](https://freehire.me/jobs/system-runtime-engineer-tsavorite-scalable-intelligence-wvetnrva), [Sarvam AI](https://www.sarvam.ai/careers)
- *Indian startups in this area:* [HrdWyr](https://inc42.com/buzz/semiconductor-startup-hrdwyr-raises-13-mn-to-build-ai-native-chips/), [Netrasemi](https://www.communicationstoday.co.in/indias-chip-design-push-gets-boost-with-netrasemi-success/), [BigEndian Semiconductors](https://yourstory.com/2026/05/bigendian-semiconductors-bags-6-million-led-by-ian-alpha-fund), [Sensesemi](https://inc42.com/?p=545791), [Mindgrove](https://inc42.com/features/why-india-semiconductor-chip-design-startups-with-ism/), [Smallest.ai](https://india.entrepreneur.com/business-news/smallest-ai-raises-usd-13-mn-in-series-a-funding-led-by-seligman-ventures)
- *Job listings, November 2026:* PyTorch: US 1,948, India 31,125; C++: India 11,621 (no reliable US count) (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: LLM inference 1.5% → 2.6% and embedded 2.8% → 3.3% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** A comparison of draft methods for on-device LLMs across real devices, measured on Spec-Bench, is new and practical.

**Job fit.** Very high for on-device ML, inference and AI-chip software roles. Barrier: high.
