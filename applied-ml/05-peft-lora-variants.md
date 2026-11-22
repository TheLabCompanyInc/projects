# Parameter-efficient fine-tuning: correctness of LoRA variants with PEFT

**12 weeks · one 48 GB GPU (L40S, RTX 6000 Ada or A6000), or a 24 GB GPU with a 1–2B model.** Most teams that adapt an open model to their own task don't retrain all of its weights. They train a small adapter, most often LoRA, which adds two thin low-rank matrices beside each weight matrix and leaves the base model frozen. Dozens of variants claim to beat plain LoRA: DoRA splits each weight into magnitude and direction, PiSSA starts the adapter from the weight's top singular vectors, and rsLoRA rescales by rank. The variants are only useful if they are implemented correctly. An adapter has to give the same output when merged into the base weights or kept separate, after saving and reloading, on a quantized base model, and when several adapters are mixed. Hugging Face PEFT is the open-source library most fine-tuning stacks build on. Work on correctness bugs in its LoRA variants, and measure whether the variants really beat LoRA when compute and parameter count are equal. Two tracks: an open-source track in PEFT and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate to advanced**

**Skills to start:** Python and PyTorch (modules, autograd, state dicts), linear algebra (matrix rank, SVD, norms), basic training-loop experience (optimizer, learning-rate schedule, mixed precision), Git.

**Why it is worth solving.** Adapter fine-tuning is now a standard product across the industry. Together AI's fine-tuning service offers [LoRA alongside full fine-tuning](https://docs.together.ai/docs/fine-tuning-overview), and Fireworks [fine-tunes LoRA adapters and deploys many of them on one base model](https://docs.fireworks.ai/fine-tuning/fine-tuning-models). vLLM [serves LoRA adapters](https://docs.vllm.ai/en/latest/features/lora.html) next to a shared base model. Thinking Machines' Tinker training API uses LoRA only ([Tinker](https://thinkingmachines.ai/tinker/)), and its study finds that for supervised fine-tuning on small-to-medium datasets, "LoRA performs the same as full fine-tuning" ([LoRA Without Regret](https://thinkingmachines.ai/blog/lora/)). Apple ships LoRA adapters on top of its on-device foundation models ([Apple](https://machinelearning.apple.com/research/introducing-apple-foundation-models)). The hard parts:

- Variants differ in subtle maths: DoRA's weight norm, PiSSA's initialization, and the scaling factors. That maths breaks easily when you merge adapters, quantize the base, cache values or reload a checkpoint.
- Papers compare variants at different ranks, learning rates and step counts, so reported gains are hard to trust.

**What students learn (technical)**

- Low-rank adaptation: the update ΔW = BA, rank, scaling (α/r against [rsLoRA's α/√r](https://arxiv.org/abs/2312.03732)), and which layers to target ([LoRA](https://arxiv.org/abs/2106.09685); [PEFT LoRA guide](https://huggingface.co/docs/peft/developer_guides/lora))
- Weight-decomposed and SVD-initialized variants: [DoRA](https://arxiv.org/abs/2402.09353) (magnitude and direction), [PiSSA](https://arxiv.org/abs/2404.02948) (principal singular vectors), and [VeRA](https://arxiv.org/abs/2310.11454) (shared random matrices)
- Equivalence invariants: a merged adapter must match the unmerged one, a save/reload round trip must change nothing, and changing adapter strength must invalidate cached values
- Adapters on quantized bases: 4-bit and 8-bit base weights and dequantization in the delta-weight path ([QLoRA](https://arxiv.org/abs/2305.14314); [PEFT quantization](https://huggingface.co/docs/peft/developer_guides/quantization))
- Merging several adapters: task arithmetic, [TIES](https://arxiv.org/abs/2306.01708) sign election and [DARE](https://arxiv.org/abs/2311.03099) dropping ([PEFT model merging](https://huggingface.co/docs/peft/developer_guides/model_merging))
- Fair comparison: matching trainable parameters, steps and tokens; seeds and variance; and forgetting, as measured in [LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673)
- Evaluating with a shared harness: exact-match math, verifiable instruction following, and multiple-choice knowledge

**Track A: open source (PEFT)**

- *Work area, not a fixed issue list.* PEFT is growing:
  - Issues and pull requests not written by bots went from 273 (May–Jul 2026) to 575 (Aug–Oct), with 117 more in November 1–21.
  - About 62 new issues arrive each month.
  - On 2026-11-21, 48 of 68 open issues had no assignee and no linked open pull request.
  - 142 of the 213 pull requests merged in Aug–Oct came from 70 outside authors.
- *Contribution rules.* PEFT's [contributing guide](https://huggingface.co/docs/peft/developer_guides/contributing) is strict:
  - Discuss the change on an issue first, and wait until a maintainer posts `/peft-triage approved` on it, optionally with your username.
  - An [automated workflow](https://github.com/huggingface/peft/blob/main/.github/workflows/triage_prs.yml) closes any pull request that does not link an approved, open issue. A pull request for an issue assigned to someone else is closed as well.
  - Do not start an issue that someone else has claimed or has a pull request for.
  - Changes that could alter a method's outputs must follow the [method-change checklist](https://github.com/huggingface/peft/blob/main/.ai/skills/peft-method-changes/SKILL.md).

  Post a reproducer and a short fix plan in week 1, and expect to wait for approval.
- *Example open, unassigned issues (2026-11-21):*
  - [#4215 saving a merged embedding adapter applies the weights twice after reload](https://github.com/huggingface/peft/issues/4215)
  - [#4213 VeRA/PVeRA/RandLoRA adapters on a subset of targets save but fail to reload](https://github.com/huggingface/peft/issues/4213)
  - [#4193 DoRA caching returns wrong outputs after the adapter strength changes](https://github.com/huggingface/peft/issues/4193)
  - [#4169 ties and dare_ties elect the majority sign before applying adapter weights](https://github.com/huggingface/peft/issues/4169)
  - [#4125 RandLoRA uses the wrong matrix multiplication in the 8-bit/4-bit delta weight](https://github.com/huggingface/peft/issues/4125)
- *Work:* take two or three issues to merged pull requests. Each fix needs a regression test that fails before the fix, usually an equivalence check: merged against unmerged, or before and after a save. Two outside contributors already want #4125, and a commenter on #4169 has a local fix, so read the thread before asking for either. A second route is the [method comparison suite](https://github.com/huggingface/peft/tree/main/method_comparison), which welcomes new experiment configurations for methods that have few results.
- *Alternates for advanced teams.* Two other projects work for teams ready for heavier post-training:
  - [trl](https://github.com/huggingface/trl): preference and RL trainers built on PEFT. Its [contributing guide](https://github.com/huggingface/trl/blob/main/CONTRIBUTING.md) refuses fully AI-generated pull requests from first-time contributors.
  - [unsloth](https://github.com/unslothai/unsloth): fast LoRA and QLoRA kernels, with 181 outside authors in Aug–Oct.
- *Deliverables:* merged fixes with regression tests; a short note on each bug class and how to test for it.

**Track B: self-contained**

- **Setup.** Compare LoRA, DoRA, PiSSA, rsLoRA and one more (VeRA or LoRA-FA) at an equal trainable-parameter budget and equal compute.
  - Use one base model: [Llama-3.2-3B](https://huggingface.co/meta-llama/Llama-3.2-3B) on a 48 GB GPU, or [Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B) on a 24 GB GPU.
  - Keep training steps, tokens and the learning-rate schedule the same for every method. Choose each method's rank so that trainable parameters match within 5%. Tune the learning rate per method on a small grid.
- **Training data.** Train on two tasks:
  - [MetaMathQA](https://huggingface.co/datasets/meta-math/MetaMathQA) for math, evaluated on GSM8K.
  - A sample of [Tulu 3 SFT](https://huggingface.co/datasets/allenai/tulu-3-sft-mixture) for instruction following, evaluated on IFEval.

  Measure forgetting on MMLU-Pro. Use three seeds per configuration, and report mean and spread.
- **Correctness tests.** Write a test suite that every method must pass:
  - merged and unmerged outputs match within a set tolerance;
  - saving and reloading changes nothing;
  - the same holds on a 4-bit base;
  - changing adapter strength or switching adapters gives fresh outputs.

  Report any failure upstream as a PEFT issue with a reproducer.
- **Compute budget.** PEFT's reference LoRA run takes about 16 minutes of training on an L40S (5,000 steps, Llama-3.2-3B, rank 32, peak 22.3 GB). Five methods × 3 ranks × 3 seeds × 2 tasks is about 90 runs, roughly 30–40 GPU-hours with evaluation. Cloud GPU time works if the team has no local card.
- *Deliverables:* the training and evaluation harness with the correctness tests; a report of accuracy against trainable parameters and wall-clock time for each method, with forgetting and seed variance.

**Timeline**

1. Weeks 1–2:
   - Install PEFT from source and run its test suite.
   - Reproduce one result from the [MetaMathQA comparison](https://github.com/huggingface/peft/tree/main/method_comparison/MetaMathQA) and set up [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness).
   - Post reproducers on the chosen issues (Track A), or fix the parameter budgets and the learning-rate grid (Track B).
2. Weeks 3–5: wait for triage approval and write failing regression tests (Track A), or build the correctness test suite and run the LoRA baselines (Track B).
3. Weeks 6–9: fix the issues and go through review (Track A), or run the full method × rank × seed grid on both tasks (Track B).
4. Weeks 10–11: evaluate on GSM8K, IFEval and MMLU-Pro; measure before-and-after outputs for the fixes, or forgetting and variance for the comparison.
5. Week 12: write up.

**Industry benchmark.** Report results on three benchmarks, all run through the same harness and prompt template:

- [GSM8K](https://github.com/openai/grade-school-math) ([paper](https://arxiv.org/abs/2110.14168)): 1,319 grade-school math test problems scored by exact match. PEFT's own [method comparison](https://huggingface.co/spaces/peft-internal-testing/PEFT-method-comparison) uses it to rank adapters trained on MetaMathQA.
- [IFEval](https://huggingface.co/datasets/google/IFEval) ([paper](https://arxiv.org/abs/2311.07911)): 541 prompts with instructions that can be checked automatically.
- [MMLU-Pro](https://github.com/TIGER-AI-Lab/MMLU-Pro) ([paper](https://arxiv.org/abs/2406.01574)): 12,032 ten-option questions across 14 subjects, used here to measure what fine-tuning forgets.

Report the number of trainable parameters and GPU-hours next to every score.


**Team.** One student owns the GPU environment, data and training runs, one the fixes or the correctness test suite, and one evaluation and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Together AI](https://job-boards.greenhouse.io/togetherai/jobs/5274195007), [Cohere](https://jobs.ashbyhq.com/cohere/eef82766-7e31-430f-a102-bc33a5022597)
- *India:* [Together AI](https://job-boards.greenhouse.io/togetherai/jobs/5180155007)
- *Indian startups in this area:* [Sarvam](https://jobs.ashbyhq.com/sarvam/e9fb1269-fc4b-4879-aa35-0b75a8c83611)
- *Job listings, November 2026:* LLM: US 7,914, India 22,402 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: LLMs 11.3% → 13.0% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for post-training, fine-tuning-platform and applied ML roles. Barrier: medium to high (PyTorch internals, linear algebra and careful experiment design).
