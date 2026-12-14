# Finding and fixing lowering bugs in the Triton compiler

**Taken by:** BMS College of Engineering (BMS CoE), December 2026.

**12 weeks · Linux laptop or desktop; an NVIDIA GPU of compute capability 8.0 or newer (RTX 30-series or later) helps but is not required.** Triton is a language and compiler that turns short Python functions into fast GPU programs ("kernels"). PyTorch's compiler generates Triton kernels, and so does the vLLM serving engine through it. Each kernel passes through a chain of MLIR "lowering" steps, each rewriting the program into a form closer to the hardware, down to GPU assembly (PTX on NVIDIA). A bug in any step produces a compiler crash, wrong results, or code that a given GPU cannot run. Find such bugs systematically and fix them. Two tracks: an open-source track in Triton and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, C++, how a compiler works (a compilers course helps), building a large project from source.

**Why it is worth solving.** Triton kernels sit inside the serving path of large language models. In vLLM, torch.compile "is enabled by default and is a critical part of the framework", and its logs show PyTorch's Inductor backend autotuning generated Triton matrix-multiply kernels ([vLLM torch.compile design](https://docs.vllm.ai/en/latest/design/torch_compile.html)). A miscompiled kernel there gives wrong model outputs or a crash at startup. New GPU generations and number formats (FP8, FP4) keep adding cases that each lowering step must handle. Many open bugs are code that is legal on one GPU generation but illegal on another. Differential testing, which runs the same program through two implementations and compares the results, is the standard way compiler teams find such bugs ([Csmith, PLDI 2011](https://users.cs.utah.edu/~regehr/papers/pldi11-preprint.pdf)).

**What students learn (technical)**

- Triton's compilation pipeline: Python kernel → Triton MLIR dialects → GPU-specific dialects → LLVM → PTX
- Data layouts on the GPU, meaning how the elements of a block are spread over threads, and how they are converted between lowering steps
- How the target GPU generation (Ampere, Ada, Hopper, Blackwell) changes the instructions a lowering may emit ([PTX reference](https://docs.nvidia.com/cuda/parallel-thread-execution/))
- MLIR verifiers, pattern rewrites and how a bad rewrite crashes the compiler
- Writing minimal `lit` tests, which run a pass on a small MLIR file and check the output text ([FileCheck best practices](https://mlir.llvm.org/getting_started/TestingGuide/))
- Differential testing and fuzzing of compilers, and minimizing a failing input to a small reproducer
- Validating generated code without a GPU, by assembling PTX for each target with NVIDIA's `ptxas` ([CUDA compiler driver](https://docs.nvidia.com/cuda/cuda-compiler-driver-nvcc/))

**Track A: open source (Triton)**

- *Work area, not a fixed issue list.* Triton is growing. Issues and pull requests not written by bots went from 937 (May–Jul 2026) to 1,388 (Aug–Oct), with 315 more in November 1–21. Issues alone went from 109 to 185. On 2026-11-21, 825 open issues had no assignee and no linked open pull request. New issues arrive at 20–80 a month (55 in November 1–21).
- *Who reviews.* The nine core maintainers own the NVIDIA backend and the project overall; module maintainers own the AMD backend, the interpreter and the profiler ([CONTRIBUTING](https://github.com/triton-lang/triton/blob/main/CONTRIBUTING.md)). In Aug–Oct, 483 pull requests from 118 authors without member or collaborator status were merged. That count includes engineers at companies that build on Triton, not only independent contributors.
- *Contribution rules.* Maintainers commit to accepting functional bug fixes that "include minimized unit tests". They also say contributors "should not expect their work to be reviewed promptly", so open pull requests early. New contributors (fewer than 3 merged pull requests) fill in a checklist in the [pull request template](https://github.com/triton-lang/triton/blob/main/.github/PULL_REQUEST_TEMPLATE.md): a non-trivial change, a commit-style description, `pre-commit` run, and tests that follow the minimal-`lit`-test rules. Design changes to IRs, APIs or passes are judged case by case and are rarely accepted from outside. There is no self-assignment: comment on the issue in week 1 with your plan.
- *Example open, unassigned issues (2026-11-21):* [#10751 block-pointer load with zero padding fails to compile for FP8](https://github.com/triton-lang/triton/issues/10751) · [#12890 FP4 conversion emits instructions Ampere and Turing GPUs cannot run](https://github.com/triton-lang/triton/issues/12890) · [#10973 cluster lowering rejects valid multi-CTA kernels on SM120 (RTX 50-series)](https://github.com/triton-lang/triton/issues/10973) · [#11072 the autotuner accepts invalid `top_k` pruning values](https://github.com/triton-lang/triton/issues/11072) · [#12616 a replicated layout races an in-place load and store on AMD GPUs](https://github.com/triton-lang/triton/issues/12616) (needs an AMD GPU to confirm)
- *Work:* take two or three issues to merged pull requests. Each fix needs a minimized regression test: a `lit` test for a lowering bug (these run without a GPU), or a Python test in `python/test/` for end-to-end behaviour. Check that fixes do not slow kernels down with TritonBench.
- *Deliverables:* merged fixes with tests; before-and-after TritonBench results for any change on a hot path.

**Track B: self-contained**

- Build a differential tester for Triton. Generate small random kernels over the operations where bugs cluster: matrix multiply, type conversions (FP8, FP4, bf16), reductions and memory access with masks and block pointers.
- Compile each kernel for several GPU generations (for example sm_80, sm_89, sm_90) and check the PTX with `ptxas`. Compare results three ways: the compiled kernel on any GPU available, Triton's CPU interpreter (`TRITON_INTERPRET=1`, [debugging guide](https://triton-lang.org/main/programming-guide/chapter-3/debugging.html)) and PyTorch eager.
- Minimize each failure to a short reproducer and check it against open and closed issues to separate new bugs from known ones.
- *Deliverables:* the tester with tests; a report of bugs found, how many were new, and how many were confirmed upstream.
- *Stretch goals:* report new bugs upstream with minimized reproducers; add an AMD target (`gfx` architectures) to the compile matrix.

**Timeline**

1. Weeks 1–2: build Triton from source ([README](https://github.com/triton-lang/triton/blob/main/README.md); it downloads a prebuilt LLVM, and if the build runs out of memory, lower `MAX_JOBS`), run `make test-nogpu`, and trace one kernel through every lowering step. Claim issues (Track A), or write the kernel generator's first operations (Track B).
2. Weeks 3–5: reproduce the chosen issues and reduce each to a failing `lit` or Python test (Track A), or add the `ptxas` check for several GPU generations and the interpreter comparison (Track B).
3. Weeks 6–9: implement fixes and respond to review (Track A), or run the tester at scale and minimize failures (Track B).
4. Weeks 10–11: measure with TritonBench that fixes do not cost speed (Track A), or triage failures against known issues and file new ones (Track B).
5. Week 12: write up.

**Industry benchmark.** Triton's own unit-test suite for correctness. [TritonBench](https://github.com/meta-pytorch/tritonbench), the PyTorch team's Triton operator benchmark, checks that fixes do not cost speed. For Track B, report the number of distinct bugs found and confirmed upstream, the measure used for compiler fuzzers since Csmith.

**Team.** One student owns the build, the test setup and TritonBench runs; one the fixes or the kernel generator; one target validation, minimization and the write-up. About 12–15 hours a week each.

**Who's hiring**

- *US:* [NVIDIA](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/US-WA-Redmond/Senior-Performance-Compiler-Engineer---Triton_JR2017806-1), [AMD](https://careers.amd.com/careers-home/jobs/92626), [OpenAI](https://jobs.ashbyhq.com/openai/0a6f6736-8743-4528-b17c-4e1f4f8ea45c)
- *India:* [NVIDIA Bengaluru](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/Senior-Applied-Research-Engineer---Accelerator-Programming-Model-and-Compiler_JR2022416), [Qualcomm Hyderabad](https://careers.qualcomm.com/careers/job/446721779183)
- *Indian startups in this area:* [Agrani Labs](https://inc42.com/buzz/ai-semiconductor-startup-agrani-labs-raises-8-mn-from-peak-xv/), [Turiyam.ai](https://inc42.com/?p=550881)
- *Job listings, November 2026:* Triton: US 240, India 213; MLIR: US 45, India 12; C++: India 11,621, no reliable US count (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: CUDA and GPU 1.8% → 2.7% of Hacker News "Who is hiring" posts. Inference-chip companies (Cerebras, Furiosa, SambaNova, Fractile, Tenstorrent, Etched, MatX) had 24 open compiler and kernel roles on 2026-11-21, 16 of them posted since May 21; compilers are flat on Hacker News "Who is hiring" (1.7% → 1.6%). India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** A differential tester that finds confirmed bugs across GPU generations in an ML compiler that PyTorch and vLLM depend on is a recognized contribution in compiler-testing research, measured by bugs found.

**Job fit.** Very high for ML-compiler and GPU-kernel roles. Barrier: medium (compiler internals and MLIR).
