# Robot log analytics on the GPU: synchronizing, segmenting and triaging multimodal demonstrations with Rust and CUDA

**Taken by:** Mar Baselios College of Engineering and Technology (MBCET), December 2026.

**12 weeks · GPU only.** A robot demonstration is recorded as many sensor streams at once: cameras, microphones, force/torque, joint states. Each stream runs at its own rate and has its own timestamps. Before anyone can learn from these logs or debug a failed run, the streams have to be aligned and each run cut into phases (pick, insert, remove, place), and the point where a run failed has to be found. Done in Python, this is slow at dataset scale. Build a Rust library with CUDA kernels that does it fast on the public REASSEMBLE dataset, and measure speed and accuracy against published baselines. Two tracks: an open-source track in rosbag2, the ROS 2 recording and playback tool, and a self-contained track that needs no upstream merge.

**Difficulty: Advanced**

**Skills to start:** Rust or C++, CUDA basics, Python, basic signal processing (sampling, interpolation).

**Why it is worth solving.** Robot learning now runs on large multimodal datasets. Open X-Embodiment pools data from 22 robots across 21 institutions ([arXiv 2310.08864](https://arxiv.org/abs/2310.08864)). DROID has 76k trajectories, or 350 hours, from 564 scenes ([arXiv 2403.12945](https://arxiv.org/abs/2403.12945)). REASSEMBLE has 4,551 contact-rich assembly demonstrations with video, audio, event-camera, force/torque and joint data, saved at each sensor's native rate "without downsampling or synchronization" ([arXiv 2502.05086](https://arxiv.org/abs/2502.05086)). ROS 2 records such logs with rosbag2, whose default storage format is [MCAP](https://mcap.dev/spec) ([source](https://github.com/ros2/rosbag2/blob/rolling/rosbag2_storage/src/rosbag2_storage/default_storage_id.cpp)). Researchers are now exposing robot logs to language-model agents as tools ([ROSBag MCP Server, arXiv 2511.03497](https://arxiv.org/abs/2511.03497)). The hard parts are aligning streams with different clocks and rates without bias, segmenting runs where the published baseline reaches only 61.5% frame accuracy, finding where in a run a failure began, and doing all of this at a speed that keeps up with the data.

**What students learn (technical)**

- Multirate time alignment: timestamps against arrival time, clock offsets, resampling and interpolation, and the errors each introduces
- GPU programming: memory coalescing, shared memory, batched kernels and host–device transfer ([CUDA programming guide](https://docs.nvidia.com/cuda/cuda-programming-guide/index.html), [best practices](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html))
- Memory safety at a language boundary: what safe host code guarantees, and what GPU kernels and foreign function calls do not
- Temporal action segmentation and its standard metrics: frame accuracy, edit score and F1 at overlap thresholds ([MS-TCN](https://arxiv.org/abs/1903.01945))
- Comparing runs with dynamic time warping and its differentiable form ([Soft-DTW](https://arxiv.org/abs/1703.01541)), and parallelizing all-pairs comparison on a GPU
- Failure detection against failure localization: classifying a run as failed compared with finding when it went wrong
- Robot log formats and recording: chunked, indexed container files (MCAP, HDF5), message serialization, and recorder back-pressure
- Benchmarking: throughput and latency percentiles against a CPU reference, with fixed inputs

**Track A: open source (rosbag2)**

- *Work area, not a fixed issue list.* rosbag2 is growing. Issues and pull requests not written by bots went from 34 (May–Jul 2026) to 67 (Aug–Oct), and issues alone from 8 to 13. Outside contributors wrote 45 of the 60 pull requests merged since May 2026. 88 of the 99 open issues had no assignee on 2026-11-21. These issues are examples: pick and announce yours on the issue in week 1.
- *Example open, unassigned issues (2026-11-21):* [#2383 player does not stop when a playback duration or end time is set](https://github.com/ros2/rosbag2/issues/2383) · [#2251 make_serialized_message copies without checking buffer size](https://github.com/ros2/rosbag2/issues/2251) · [#2220 write multiple chunks concurrently, split by topic or schema](https://github.com/ros2/rosbag2/issues/2220) · [#2269 record options do not survive a YAML round trip](https://github.com/ros2/rosbag2/issues/2269) · [#2239 publish a clock during playback when the bag has none](https://github.com/ros2/rosbag2/issues/2239)
- *Work:* build rosbag2 from source ([developing guide](https://github.com/ros2/rosbag2/blob/rolling/DEVELOPING.md), [contributing](https://github.com/ros2/rosbag2/blob/rolling/CONTRIBUTING.md)), reproduce two or three issues with a failing test, and fix them. For performance work such as #2220, measure with [rosbag2_performance_benchmarking](https://github.com/ros2/rosbag2/tree/rolling/rosbag2_performance/rosbag2_performance_benchmarking) before and after.
- *Deliverables:* merged fixes with tests; before-and-after recording throughput and dropped-message counts.

**Track B: self-contained**

- Build a Rust library that reads REASSEMBLE's HDF5 files ([hdf5-rust](https://github.com/metno/hdf5-rust)), with an [MCAP](https://github.com/foxglove/mcap/tree/main/rust) reader as a second input format. It should align every stream to a common timeline on the GPU, with CUDA kernels launched through [cudarc](https://github.com/chelsea0x3b/cudarc).
- Segment each demonstration into REASSEMBLE's actions (pick, insert, remove, place) from force/torque and joint signals. Add a batched dynamic-time-warping kernel that compares each run with successful runs of the same action, and use it to localize where a failed run diverges.
- Expose the library to Python with [PyO3](https://github.com/PyO3/pyo3), to ROS 2 as a live node with [rclrs](https://github.com/ros2-rust/ros2_rust), and to AI agents as MCP tools with [rmcp](https://github.com/modelcontextprotocol/rust-sdk). Score an agent's triage of failed runs against the labels. Writing kernels in Rust with [Rust-CUDA](https://github.com/Rust-GPU/rust-cuda), which is still at an early stage, is a stretch goal.
- *Deliverables:* the crate with tests and Python bindings, a ROS 2 node and an MCP server; a report on speedup over NumPy/SciPy and [tslearn](https://github.com/tslearn-team/tslearn) and over CPU-only Rust, plus segmentation, failure detection and failure localization against REASSEMBLE's labels.

**Hardware and tools**

- One GPU per student: any GeForce RTX, 20-series or newer, with 8 GB of VRAM or more, laptops included ([RTX 5060 family](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5060-family/)), or a cloud GPU
- Disk space for the [REASSEMBLE data](https://researchdata.tuwien.ac.at/records/0ewrv-8cb44) (CC BY 4.0; a 54.8 GiB archive of HDF5 and JSON files with action labels and success flags)
- Rust, the CUDA toolkit, Python, and a ROS 2 install for the node and for Track A

**Timeline**

1. Weeks 1–2: download REASSEMBLE and write a Rust reader; build rosbag2 from source and run its tests (Track A) or confirm the cudarc toolchain with one kernel (Track B); choose issues.
2. Weeks 3–5: reproduce the chosen issues with failing tests (Track A) or write GPU kernels for alignment and resampling, checked against a CPU reference (Track B).
3. Weeks 6–8: fix the issues (Track A) or add segmentation and the batched DTW kernel, validated against the labels (Track B).
4. Weeks 9–10: run rosbag2 performance benchmarks before and after (Track A) or add PyO3 bindings, the rclrs node and the MCP server (Track B).
5. Week 11: benchmark speed and accuracy on the full dataset; train a success and failure classifier on extracted features (4,035 successful and 516 failed demonstrations).
6. Week 12: publish the crate or merged fixes, the benchmarks and the write-up.

**Industry benchmark.** REASSEMBLE's published baselines ([arXiv 2502.05086](https://arxiv.org/abs/2502.05086)): temporal action segmentation with DiffAct reaches 61.5% frame accuracy, edit score 47.8, and F1@10/25/50 of 63.3/58.4/44.1. Failure detection with ConditionNET reaches 96% accuracy, precision and recall. Report the same metrics in the standard protocol from [MS-TCN](https://arxiv.org/abs/1903.01945), using the dataset's own train and validation splits. For speed, report throughput and p50/p95 latency against NumPy/SciPy, tslearn and CPU-only Rust on identical inputs. For Track A, use rosbag2's own [performance benchmarking](https://github.com/ros2/rosbag2/tree/rolling/rosbag2_performance/rosbag2_performance_benchmarking) package.

**Team.** One student owns the data layer and readers (and Track A fixes), one the CUDA kernels, and one the bindings, ROS 2 node, MCP server and benchmarks. About 12–15 hours a week each; the first three weeks have a steep learning curve.

**Who's hiring**

- *US:* [Physical Intelligence](https://jobs.ashbyhq.com/physicalintelligence/1f6cf3eb-f70f-480b-9fff-befd56c7fd07), [Bedrock Robotics](https://jobs.ashbyhq.com/bedrock-robotics/3ea721d7-eed6-44b3-a5b7-1e6698bf621f)
- *India:* [NVIDIA](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/Senior-System-Software-Engineer---Halos-Core-and-Robotics-Platform_JR2025421), [Intel](https://intel.wd1.myworkdayjobs.com/External/job/India-Bangalore/Robotics-and-Physical-AI-Developer-Support-Engineer_JR0288519)
- *Indian startups in this area:* [CynLr](https://jobs.ashbyhq.com/cynlr/770171cb-9407-4903-b87a-99f39b620710)
- *Job listings, November 2026:* robotics: US 4,618, India 7,283; Rust: US 1,827, India 121 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: robotics 2.3% → 4.5% and CUDA and GPU 1.8% → 2.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Paper potential: Yes (workshop).** The published segmentation baseline on REASSEMBLE is weak (61.5% accuracy), and the failure baseline classifies whole runs without saying when they failed. Measuring whether force/torque-aware segmentation and DTW-based localization close that gap, and at what speed, is an open, measurable question that suits a robot-learning or robot-data workshop.

**Job fit.** High for robot data infrastructure, GPU systems and ROS 2 tooling roles; weak for simulation engineer roles. Barrier: high (CUDA, Rust or C++, and multirate signal handling).
