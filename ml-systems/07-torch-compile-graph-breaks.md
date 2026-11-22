# Finding and fixing graph breaks in torch.compile

**12 weeks · laptop with 16 GB RAM, Linux or macOS, no GPU.** PyTorch's compiler (torch.compile) speeds models up by capturing them as a graph of tensor operations and optimizing the graph as a whole. When it meets Python code it cannot capture, it "breaks" the graph into pieces that run separately, losing optimizations. Find the most common causes of graph breaks in real models and fix them in the compiler's front end, TorchDynamo. Counting graph breaks needs no GPU: `torch.compile(model, backend="eager")` runs only the capture step, on CPU. Most TorchDynamo code is Python, so PyTorch's `tools/nightly.py` sets up a development checkout with prebuilt binaries and no C++ compile ([CONTRIBUTING](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md)). A full source build is needed only for C++ changes. It needs at least 10 GB of free disk and 30–60 minutes ([README](https://github.com/pytorch/pytorch#from-source)); the README gives no RAM figure, and memory use grows with the number of parallel compile jobs, so on a 16 GB laptop limit them with `MAX_JOBS`. Two tracks: an open-source track in PyTorch and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, PyTorch, reading unfamiliar code, basic compiler ideas (what a graph and an interpreter are).

**Why it is worth solving.** PyTorch's [troubleshooting guide](https://docs.pytorch.org/docs/2.15/user_guide/torch_compiler/torch.compiler_troubleshooting.html) explains the cost: "Because the computation graph is broken up, we lose optimization opportunities, so model code should avoid graph breaks whenever possible." It lists data-dependent if-statements, many Python built-in functions and C functions as typical causes. The cost reaches AI serving directly. In the vLLM serving engine, torch.compile "is enabled by default and is a critical part of the framework" ([vLLM torch.compile design](https://docs.vllm.ai/en/latest/design/torch_compile.html)). The design of TorchDynamo is described in the [PyTorch 2 paper (ASPLOS 2024)](https://pytorch.org/blog/pytorch-2-paper-tutorial/). The hard part is that each fix must teach TorchDynamo to model a piece of Python exactly, or it produces silently wrong results instead of a graph break.

**What students learn (technical)**

- How TorchDynamo captures a model: tracing Python bytecode, guards (checks that decide when a captured graph can be reused), and recompilation when guards fail
- Why graphs break: data-dependent control flow, unsupported Python features, tensor subclasses, dynamic shapes
- How a captured graph is lowered: AOTAutograd for the backward pass, then Inductor's generated kernels
- Diagnosing compilation with `torch._dynamo.explain`, `TORCH_LOGS` and [tlparse](https://github.com/pytorch/tlparse) logs
- Writing a compiler fix with a regression test that passes a very large project's review

**Track A: open source (PyTorch)**

- *Work area, not a fixed issue list.* PyTorch issues mentioning graph breaks went from 54 (May–Jul 2026) to 102 (Aug–Oct), and issues for the PyTorch 2 compiler team (label `oncall: pt2`) from 746 to 825. On 2026-11-21, 271 open TorchDynamo issues (label `module: dynamo`) had no assignee and no linked open pull request. New compiler issues arrive at 197–326 a month.
- *Who reviews.* Reviewers are requested through CODEOWNERS; a triage bot assigns reviewers for a few modules. In Aug–Oct, 195 of the 424 merged TorchDynamo pull requests carried the `open source` label PyTorch puts on outside contributions; they came from 78 authors.
- *Contribution rules.* A pull request is closed automatically unless it links an issue labeled `actionable` or names a maintainer who agreed to the change ([PR lifecycle](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md)). Only 9 of the 271 free TorchDynamo issues were labeled `actionable` on 2026-11-21, so for any other issue, post your diagnosis on it and ask a maintainer to mark it `actionable` before writing the fix. An unassigned issue is, in the guide's words, "one where we are looking for help from the community". The [AI policy](https://github.com/pytorch/pytorch/blob/main/AI_POLICY.md) allows AI tools, but AI-written text must be disclosed and contained, and "We do not accept contributions created by fully autonomous agents". Pull requests with no update for 60 days are marked stale and closed 30 days later.
- *Example open, unassigned issues (2026-11-21):* [#204349 logging calls such as `warning_once` cause graph breaks](https://github.com/pytorch/pytorch/issues/204349) (labeled `actionable`) · [#205991 an instance attribute returns a stale value after the class attribute changes](https://github.com/pytorch/pytorch/issues/205991) · [#205850 a `__torch_function__` subclass returning `NotImplemented` cannot be compiled](https://github.com/pytorch/pytorch/issues/205850) · [#205292 data-dependent ops on an empty tensor fail to compile](https://github.com/pytorch/pytorch/issues/205292) · [#198568 an `nn.Parameter` built inside `forward` causes a graph break and a wrong-sized bias](https://github.com/pytorch/pytorch/issues/198568)
- *Work:* run your own small graph-break census on 10–20 models from PyTorch's benchmark lists, then take two or three of the most common causes (or matching open issues) to merged pull requests. Each fix needs a regression test, following the [contribution guide](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md).
- *Deliverables:* merged PyTorch fixes with tests; graph-break counts before and after on the census models.

**Track B: self-contained**

- Build a graph-break census across a model zoo: compile the models in PyTorch's own benchmark lists ([Hugging Face, timm and TorchBench](https://github.com/pytorch/pytorch/tree/main/benchmarks/dynamo)) with `backend="eager"`, and record every graph break and recompilation with `torch._dynamo.explain` and `TORCH_LOGS`.
- Classify each break by root cause (for example data-dependent control flow, an unsupported built-in, a third-party library call, a tensor subclass) and rank the causes by how many models they affect.
- For the top cause, prototype a fix in TorchDynamo on a local branch, or a workaround in model code (for example `torch.compiler.disable` around the offending call, or rewriting the control flow with `torch.cond`). Measure how many breaks it removes across the zoo and check outputs still match eager.
- *Deliverables:* the census tool with tests; a report of root causes ranked by frequency; the prototype with before-and-after break counts and a correctness check.
- *Stretch goals:* measure compile time and CPU speedup with the Inductor backend on the models whose breaks were removed; write a small bytecode tracer for a subset of Python to show where TorchDynamo has to give up.

**Timeline**

1. Weeks 1–2: set up a development checkout with `tools/nightly.py`, compile a few models with `backend="eager"`, and read `torch._dynamo.explain` output and tlparse logs. Claim issues and ask for `actionable` labels (Track A), or script the census over the benchmark lists (Track B).
2. Weeks 3–5: run a small census and reproduce the chosen issues as failing tests (Track A), or run the full census and classify causes (Track B).
3. Weeks 6–9: implement fixes and respond to review (Track A), or prototype the fix or workaround for the top cause (Track B).
4. Weeks 10–11: rerun the census to measure breaks removed by the fixes (Track A) or the prototype (Track B), and check outputs against eager.
5. Week 12: write up.

**Industry benchmark.** Graph-break and recompilation counts on PyTorch's Hugging Face, timm and [TorchBench](https://github.com/pytorch/benchmark) model sets, before and after. These are the suites PyTorch's own compiler dashboard runs. Add compile time and speedup on the models whose breaks were removed.

**Team.** One student owns the setup, the census and the model zoo; one the fixes or the prototype for the top cause; one root-cause classification, correctness checks and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [Intel](https://intel.wd1.myworkdayjobs.com/External/job/US-California-Folsom/AI-Software-Development-Engineer_JR0288724), [AMD](https://careers.amd.com/careers-home/jobs/93053), [Qualcomm](https://careers.qualcomm.com/careers/job/446722177119)
- *India:* [Intel Bengaluru](https://intel.wd1.myworkdayjobs.com/External/job/India-Bangalore/AI-Software-Engineer---AI-Frameworks_JR0288900), [AMD Hyderabad](https://careers.amd.com/careers-home/jobs/91921)
- *Indian startups in this area:* [Agrani Labs](https://inc42.com/buzz/ai-semiconductor-startup-agrani-labs-raises-8-mn-from-peak-xv/), [Turiyam.ai](https://inc42.com/?p=550881)
- *Job listings, November 2026:* PyTorch: US 1,948, India 31,125 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: Inference-chip companies (Cerebras, Furiosa, SambaNova, Fractile, Tenstorrent, Etched, MatX) had 24 open compiler and kernel roles on 2026-11-21, 16 of them posted since May 21; compilers are flat on Hacker News "Who is hiring" (1.7% → 1.6%). India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for ML-compiler and PyTorch framework roles, and for inference teams that tune models for torch.compile. Barrier: medium (TorchDynamo internals and PyTorch's review process).
