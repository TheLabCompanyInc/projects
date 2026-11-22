# Open-source PyTorch and vLLM projects: student guide

As of 2026-10-31

Each issue link is labeled **Direct** (part of the project work), **Related** (the same code or tool the project uses) or **Starter** (a first contribution to that codebase).

This guide contains nine open-source project specifications for teams of three students. Each project contributes code to vLLM or PyTorch. Seven projects run for 12 weeks and two run for 6 months, and they are listed in order of duration. Three of them need no GPU at all.

## The problem worth solving

Serving large language models (LLMs) at scale is expensive, and companies are hiring engineers who can make serving engines faster, cheaper and more reliable.

- **What frontier labs ask for.** Anthropic's inference-engine role asks for a clear model of how prefill and decode use compute, memory and interconnect; Rust or C++; profiling before optimizing; experience with caches, allocators or schedulers; and determinism and replay. It also says that model quality matters more than efficiency ([posting](https://jobs.generalcatalyst.com/companies/anthropic/jobs/92761981-performance-engineer-inference-engine), now closed). DeepMind postings ask for open-source contributions, including work on PyTorch and vLLM ([applied AI](https://jobs.anitab.org/companies/google-24698/jobs/83559721-staff-research-engineer-applied-ai-deepmind), [Gemmaverse](https://jobs.anitab.org/companies/google-24698/jobs/79917216-research-engineer-gemmaverse-variants-research-deepmind)).
- **Where the open work is.** vLLM lists its planned work by team in its [Q4 2026 roadmap](https://github.com/vllm-project/vllm/issues/61024). Eight of the nine projects target an item on it; project 7 follows the earlier Q2 2026 roadmap.
- **Why open source.** A merged pull request (PR) is public evidence of skill. The engine's own maintainers review it, and it counts the same wherever the student lives.

## At a glance

| Project | Duration | Difficulty | GPU needed | Language | Headline result |
| --- | --- | --- | --- | --- | --- |
| 1. Batch-invariant, replayable inference | 12 weeks | Intermediate | Any recent NVIDIA GPU | Python | Identical outputs across batch sizes; merged fixes |
| 2. Rust and Python frontend differential testing | 12 weeks | Intermediate | Only for final numbers | Rust, Python | Divergence report; host-overhead breakdown; merged fixes |
| 3. Speculative decoding: verification and drafting | 12 weeks | Advanced | One gaming GPU (16 GB+) or cloud | Python, Triton | Distribution-equivalence test; acceptance rate and speedup |
| 4. Roofline observability per forward pass | 12 weeks | Intermediate | Only for validation | Python | Where time and memory traffic go, per step |
| 5. Faster vLLM CI | 12 weeks | Beginner to intermediate | None | Python | Shorter time to signal; flaky tests quarantined |
| 6. AI-agent CI shepherd | 12 weeks | Beginner to intermediate | None | Python or Rust | Agent triage of CI failures |
| 7. torch.compile graph-break fixes | 12 weeks | Intermediate | None | Python, C++ | Merged PyTorch fixes; fewer graph breaks |
| 8. Production FP4 KV cache | 6 months | Advanced | Blackwell, plus some Hopper time | Python, Triton or CUDA | Accuracy-validated FP4 KV-cache configurations |
| 9. Disk-backed KV offloading with agent-aware eviction | 6 months | Advanced | One recent NVIDIA GPU and an NVMe SSD | Python, Rust or C++ | Higher cache hit rate, lower time to first token |

## Hardware requirements

- **No GPU (projects 5, 6 and 7):** a laptop. vLLM runs on a CPU for development ([CPU install](https://docs.vllm.ai/en/latest/getting_started/installation/cpu.html)), and the front end of torch.compile works the same way on any device.
- **CPU first (projects 2 and 4):** develop on a CPU, then use a few hours of cloud or lab GPU time at the end for final numbers.
- **One recent NVIDIA GPU (projects 1 and 9):** an RTX 4090, or a cloud L4 or H100. Project 9 also needs a fast NVMe SSD.
- **A specific GPU (projects 3 and 8):** project 3 needs a Hopper GPU (H100 or H200) or a Blackwell GPU. Project 8 needs a Blackwell GPU for native 4-bit floating point (FP4), such as an RTX 50-series card or a cloud B200, plus some cloud Hopper time in month 4.
- **Do not use upstream CI for day-to-day testing.** vLLM's GPU continuous integration (CI) runs on a PR only after a maintainer approves it or adds the `ready` label ([contributing guide](https://docs.vllm.ai/en/latest/contributing/)). Use it for final validation only.

## Getting started: the CI on-ramp

The barrier to entry is moderate. It comes mostly from learning a large codebase, not from hardware.

- **Setup is light.** Python-only vLLM changes install without compiling: `VLLM_USE_PRECOMPILED=1 uv pip install -e .` ([guide](https://docs.vllm.ai/en/latest/contributing/)). Building PyTorch from source takes longer.
- **Start with CI, whichever project you choose.** In weeks 1–3, each teammate aims to land one small CI fix: a flaky test, a slow test, or an entry in the [CI failures guide](https://docs.vllm.ai/en/latest/contributing/ci/failures.html). This teaches the codebase and the test matrix, and it earns maintainer trust, so later PRs are reviewed sooner.
- **The real hurdles.** The hard parts are finding a well-scoped issue and waiting for reviews, which can take days or weeks. Comment on the roadmap item and join its special interest group (SIG) channel before writing code. At the time of writing, vLLM had 17 "good first issue" and 26 "help wanted" issues, and PyTorch had 41 "good first issue" issues.

## Demand in India

- **Bengaluru:** there is clear demand. Sarvam AI's inference role asks for vLLM and CUDA ([posting](https://careers.kula.ai/sarvam-ai/2956/apply)). Coverage of its hiring lists vLLM or SGLang and KV-cache routing as standout skills ([CareerIndia](https://www.careerindia.com/news/sarvam-ai-hiring-surge-3-billion-valuation-tech-roles-2026-011-67087.html)).
- **Kerala:** no vLLM or SGLang postings were found. The state has announced an AI hub costing Rs 350 crore (about US$40 million) ([DT Next](https://www.dtnext.in/news/national/ai-emerging-tech-hub-will-be-set-up-at-rs-350-crore-says-cm-827525)). For Kerala students, these projects lead to remote, Bengaluru and international roles.

## For students

- **Without a GPU:** choose project 5, 6 or 7, or start project 2 or 4 on a CPU.
- **For DeepMind:** DeepMind works mostly in JAX on TPUs, so add a JAX component to show that the skills transfer.
- **A strong finish:** merged PRs under your names, benchmark numbers with the exact command to reproduce them, and a short write-up of what did not work.

## Sources

Every link below was opened and checked on 2026-10-31, and each arXiv ID was matched to its paper title. Issues and pull requests are linked in each project's codebase section.

**Roadmaps**

- [vLLM Q4 2026 roadmap](https://github.com/vllm-project/vllm/issues/61024) · [vLLM Q4 RL roadmap](https://github.com/vllm-project/vllm/issues/58990) · [vLLM Q2 2026 roadmap](https://github.com/vllm-project/vllm/issues/39749) · [Rust frontend engine client, #63887](https://github.com/vllm-project/vllm/issues/63887) · [forward-pass metrics, PR #52061](https://github.com/vllm-project/vllm/pull/52061) · [FP4 KV cache, PR #46963](https://github.com/vllm-project/vllm/pull/46963)

**Postings and demand**

- [Anthropic performance engineer, inference engine](https://jobs.generalcatalyst.com/companies/anthropic/jobs/92761981-performance-engineer-inference-engine) · [DeepMind applied AI](https://jobs.anitab.org/companies/google-24698/jobs/83559721-staff-research-engineer-applied-ai-deepmind) · [DeepMind Gemmaverse](https://jobs.anitab.org/companies/google-24698/jobs/79917216-research-engineer-gemmaverse-variants-research-deepmind) · [GMI Cloud](https://jobright.ai/jobs/info/6a5f6206b0f20036bc630a73)
- India: [Sarvam AI inference role](https://careers.kula.ai/sarvam-ai/2956/apply) · [CareerIndia on Sarvam hiring](https://www.careerindia.com/news/sarvam-ai-hiring-surge-3-billion-valuation-tech-roles-2026-011-67087.html) · [DT Next on Kerala's AI hub](https://www.dtnext.in/news/national/ai-emerging-tech-hub-will-be-set-up-at-rs-350-crore-says-cm-827525)

**Research**

- [Thinking Machines on nondeterminism](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) · [arXiv 2506.09501](https://arxiv.org/abs/2506.09501) · [TaxBreak, arXiv 2603.12465](https://arxiv.org/abs/2603.12465)
- [Speculative decoding, arXiv 2211.17192](https://arxiv.org/abs/2211.17192) · [EAGLE-3, arXiv 2503.01840](https://arxiv.org/abs/2503.01840) · [Roofline survey, arXiv 2402.16363](https://arxiv.org/abs/2402.16363)
- [Predictive test selection at Meta, arXiv 1810.05286](https://arxiv.org/abs/1810.05286) · [Flaky builds in GitHub Actions, arXiv 2602.02307](https://arxiv.org/abs/2602.02307) · [SWE-bench, arXiv 2310.06770](https://arxiv.org/abs/2310.06770) · [LLM unit-test improvement at Meta, arXiv 2402.09171](https://arxiv.org/abs/2402.09171)
- [PyTorch 2 paper, ASPLOS 2024](https://pytorch.org/blog/pytorch-2-paper-tutorial/) · [KIVI, arXiv 2402.02750](https://arxiv.org/abs/2402.02750) · [KVQuant, arXiv 2401.18079](https://arxiv.org/abs/2401.18079) · [QuaRot, arXiv 2404.00456](https://arxiv.org/abs/2404.00456)
- [PagedAttention, arXiv 2309.06180](https://arxiv.org/abs/2309.06180) · [CachedAttention, arXiv 2403.19708](https://arxiv.org/abs/2403.19708) · [Mooncake, arXiv 2407.00079](https://arxiv.org/abs/2407.00079)

**Tools and documentation**

- [vLLM](https://github.com/vllm-project/vllm) · [contributing guide](https://docs.vllm.ai/en/latest/contributing/) · [CPU install](https://docs.vllm.ai/en/latest/getting_started/installation/cpu.html) · [CI failures guide](https://docs.vllm.ai/en/latest/contributing/ci/failures.html) · [Buildkite pipelines](https://github.com/vllm-project/vllm/tree/main/.buildkite) · [batch-invariant mode](https://docs.vllm.ai/en/latest/features/batch_invariance.html) · [vllm bench serve](https://docs.vllm.ai/en/latest/cli/bench/serve.html)
- [PyTorch](https://github.com/pytorch/pytorch) · [PyTorch contribution guide](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md) · [torch.compile docs](https://docs.pytorch.org/docs/stable/torch.compiler.html) · [torchao](https://github.com/pytorch/ao) · [Helion](https://github.com/pytorch/helion) · [Triton](https://github.com/triton-lang/triton)
- [Hypothesis](https://github.com/HypothesisWorks/hypothesis) · [RULER](https://github.com/NVIDIA/RULER) · [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) · [LMCache](https://github.com/LMCache/LMCache) · [NIXL](https://github.com/ai-dynamo/nixl) · [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) · [MCP Rust SDK](https://github.com/modelcontextprotocol/rust-sdk)
