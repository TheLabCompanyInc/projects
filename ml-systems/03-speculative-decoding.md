# Speculative decoding: verification and drafting

**Taken by:** BMS College of Engineering (BMS CoE), December 2026.

**12 weeks · one NVIDIA GPU with 16 GB or more (a gaming card or a cloud GPU), Linux with CUDA; some Track A issues need a few hours on a rented data-center GPU; no LLM API credits.** A large language model writes one token (a word piece) per forward pass, so long answers are slow. Speculative decoding lets a small draft model guess several tokens ahead, and the large target model checks all of them in one pass. A rejection-sampling rule decides which guesses to keep, so the output follows exactly the distribution the target model alone would produce. Make the checking step (verification) faster and the drafting smarter, and build tests that catch any change in the output. Two tracks: an open-source track in vLLM and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Python, PyTorch, Triton or CUDA basics, probability.

**Why it is worth solving.** Speculative decoding is one of the main ways to cut LLM latency without changing outputs ([Leviathan et al., arXiv 2211.17192](https://arxiv.org/abs/2211.17192); [EAGLE-3, arXiv 2503.01840](https://arxiv.org/abs/2503.01840)). Inference providers list it among the techniques their serving engineers apply ([Baseten posting](https://jobs.ashbyhq.com/baseten/7cb19a05-8e5b-44cf-b3e7-19949e2eff04)). vLLM's Q4 2026 roadmap asks to "optimize fusion and kernels for low-latency inference, including rejection sampling" and to "enable block rejection sampling and probabilistic verification by default" ([#61024](https://github.com/vllm-project/vllm/issues/61024)). Block verification judges a run of draft tokens together rather than one at a time, and accepts more of them without changing the output distribution ([arXiv 2403.10444](https://arxiv.org/abs/2403.10444)). Speculation can also slow serving down ([#68081](https://github.com/vllm-project/vllm/issues/68081)) or silently change outputs when the verification and cache bookkeeping are wrong ([#62304](https://github.com/vllm-project/vllm/issues/62304)).

**What students learn (technical)**

- Why rejection sampling keeps the target model's output distribution exact, and how block verification accepts more tokens
- Draft methods and their trade-offs: draft models, EAGLE heads (small layers trained on the target's hidden states), multi-token prediction (MTP), n-gram and suffix decoding ([vLLM speculative decoding docs](https://docs.vllm.ai/en/latest/features/spec_decode.html))
- Fused GPU kernels for sampling: softmax, top-k and top-p, log-sum-exp, numeric precision (fp32 against fp64)
- KV-cache handling for accepted and rejected tokens, and scheduling draft work
- Statistical testing that two distributions match; measuring acceptance rate, speedup and when speculation hurts

**Track A: open source (vLLM)**

- *Work area, not a fixed issue list.* Speculative decoding in vLLM is growing. Issues and pull requests whose titles mention spec decode or speculative went from 413 (May–Jul 2026) to 776 (Aug–Oct), with 196 more in November 1–21. Pull requests alone went from 309 to 612, and issues from 104 to 164. New issues arrive at 27–64 a month. On 2026-11-21, 73 open issues with the `speculative-decoding` label or such a title had no assignee and no linked open pull request. Many other issues already have an open pull request, so check before you start. The rejection sampler already exists in Triton ([`rejection_sampler.py`](https://github.com/vllm-project/vllm/blob/main/vllm/v1/worker/gpu/spec_decode/rejection_sampler.py)), so the work is fusion, block verification, drafting and correctness bugs.
- *Who reviews.* 201 such pull requests were merged in Aug–Oct. 137 of them came from 105 authors who are neither vLLM organization members nor collaborators. Committers do the final merge, and a reviewer is assigned to each pull request ([contributing guide](https://docs.vllm.ai/en/latest/contributing/index.html)).
- *Contribution rules.* Commits need a DCO sign-off (`git commit -s`). Pull request titles start with a bracketed tag such as `[Spec Decode]`. Changes over 500 lines need an RFC issue first. AI-assisted work is allowed, but you must review every line, disclose it in the pull request and mark the commits; "pure agent" pull requests are refused. Contributors without write access may have 6 open pull requests at a time. There is no self-assignment, so comment on the issue in week 1 with your plan.
- *Example open, unassigned issues (2026-11-21):* [#62304 n-gram drafts on hybrid Qwen3.5 models give wrong greedy outputs when partly accepted](https://github.com/vllm-project/vllm/issues/62304) · [#63593 MTP with every draft rejected diverges from target-only decoding](https://github.com/vllm-project/vllm/issues/63593) · [#57941 illegal memory access when the draft model's context is shorter than the target's](https://github.com/vllm-project/vllm/issues/57941) · [#53063 DFlash draft model does not inherit the target's RoPE layout](https://github.com/vllm-project/vllm/issues/53063) · [#69154 GLM-5.3-Flash with MTP and prefix caching emits one repeated token](https://github.com/vllm-project/vllm/issues/69154)
- *Work:* write a distribution-equivalence test (speculation on against speculation off, plus the all-reject case from #63593), then take two or three issues to merged pull requests. Bug fixes need a reproducer and a regression test that fails before the fix. #62304 was reproduced on an RTX 3090; #63593 and #69154 were reported on large models and data-center GPUs, so try a smaller model of the same family first and rent a GPU only to confirm. Performance changes, such as building on the open [#65101 exact top-p cutoffs](https://github.com/vllm-project/vllm/pull/65101) and [#65103 reusing its log-sum-exp in verification](https://github.com/vllm-project/vllm/pull/65103), need before-and-after numbers from `vllm bench serve`.
- *Deliverables:* the equivalence test (the core result); merged fixes with tests; measured acceptance rate and speedup.

**Track B: self-contained**

- Build a draft–verify loop in PyTorch with [Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B) as the target and [Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) as the draft. Both use the same tokenizer (vocabulary of 151,936 tokens), and in bf16 they need about 9 GB of weights, so both fit on one 16 GB GPU. Measure the speedup over target-only decoding in week 2. If it is below 1.2×, switch the target to [Qwen3-8B-AWQ](https://huggingface.co/Qwen/Qwen3-8B-AWQ), a 4-bit version of a larger model with the same tokenizer.
- Implement token-level rejection sampling and block verification as Triton kernels ([Triton tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html)), then plug them into the loop.
- Test that each method produces the target model's distribution: compare token frequencies from many samples with a chi-squared test, and check greedy outputs token by token. Compare acceptance rate and speedup across temperatures and draft lengths.
- *Deliverables:* the kernels with statistical tests; a report on when each method helps and when speculation hurts.
- *Stretch goals:* add an n-gram drafter that needs no draft model; compare with Hugging Face's built-in assisted generation ([generation strategies](https://huggingface.co/docs/transformers/main/en/generation_strategies)) on the same pair.

**Timeline**

1. Weeks 1–2: run vLLM with speculative decoding using a draft model and n-gram drafts, and profile verification at batch sizes 1 and 16. Comment on chosen issues (Track A), or build the draft–verify loop and measure the baseline speedup (Track B).
2. Weeks 3–5: write the distribution-equivalence test and reproduce the chosen issues (Track A), or write the token-level rejection-sampling kernel and its statistical tests (Track B).
3. Weeks 6–9: fix the issues and respond to review (Track A), or add block verification and test it the same way (Track B).
4. Weeks 10–11: benchmark with draft-model, EAGLE, MTP and n-gram drafts (Track A), or sweep temperatures and draft lengths (Track B).
5. Week 12: write up.

**Industry benchmark.** Acceptance rate and end-to-end speedup against no speculation, measured with [`vllm bench serve`](https://docs.vllm.ai/en/latest/cli/bench/serve.html); comparison with the speedups reported for block verification ([arXiv 2403.10444](https://arxiv.org/abs/2403.10444)) and EAGLE-3 ([arXiv 2503.01840](https://arxiv.org/abs/2503.01840)). Report percentiles, not averages.

**Team.** One student owns the GPU setup, profiling and benchmarks, one the fixes or the kernels, and one the equivalence tests and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Baseten](https://jobs.ashbyhq.com/baseten/7cb19a05-8e5b-44cf-b3e7-19949e2eff04), [Together AI](https://job-boards.greenhouse.io/togetherai/jobs/5186628007), [Anyscale](https://jobs.ashbyhq.com/anyscale/1cf38233-8aa0-47f8-9d85-65ce27bc3047)
- *India:* [Sarvam AI](https://jobs.ashbyhq.com/sarvam/7d2faba2-21a1-4a8a-aff5-f708a6959195), [NVIDIA Bengaluru](https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite/job/India-Bengaluru/Senior-Performance-Engineer---DGX-Cloud_JR2024012)
- *Indian startups in this area:* [Smallest.ai](https://india.entrepreneur.com/business-news/smallest-ai-raises-usd-13-mn-in-series-a-funding-led-by-seligman-ventures), [Gnani.ai](https://inc42.com/buzz/gnani-ai-raises-10-mn-to-build-sovereign-ai-voice-agents/), [Turiyam.ai](https://inc42.com/?p=550881)
- *Job listings, November 2026:* vLLM: US 292, India 252; Triton: US 240, India 213 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: LLM inference 1.5% → 2.6% and CUDA and GPU 1.8% → 2.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** A comparison of token-level and block verification across temperatures and draft lengths (Track B), with serving measurements across draft methods (Track A), including when speculation hurts, extends arXiv 2403.10444.

**Job fit.** Very high for inference-performance roles. Barrier: high (GPU kernels and probability).
