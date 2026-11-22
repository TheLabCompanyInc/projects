# Onboard AI for Earth observation: cloud detection on a Jetson Orin Nano

**12 weeks · Jetson Orin Nano.** An Earth-observation satellite collects far more pixels than it can send to the ground, and much of what it sees is cloud. Running a neural network on board to flag cloudy images lets the satellite drop or deprioritize them before downlink. Train a cloud-segmentation model on Sentinel-2 data, compress it, and run it on a small embedded GPU computer, measuring accuracy, latency and energy per image as a flight computer would have to. Two tracks: an open-source track in TorchGeo and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, PyTorch and convolutional networks, basic C++ or Rust, Linux on a development board, basic quantization ideas (int8, fp16).

**Why it is worth solving.** Onboard filtering is now a hiring area across the space industry. SpaceX is hiring software engineers for its AI satellites ([posting](https://job-boards.greenhouse.io/spacex/jobs/8676015002)), and Muon Space is hiring a GPU software specialist for onboard compute ([posting](https://job-boards.greenhouse.io/muonspace/jobs/5214201007)). ESA's Φ-Sat-1 showed that a neural network can discard cloudy images in orbit ([Ubotica](https://www.ubotica.com/news/successful-launch-of-ground-breaking-ai-enabled-earth-observation-satellite)). The hard parts are getting a model small and fast enough for a power-limited computer without losing accuracy on thin cloud and cloud shadow, keeping on-board preprocessing exactly the same as in training, and reporting latency and energy honestly. The AI work is the project itself: a segmentation network compressed and deployed at the edge. Compare it against the pretrained Earth-observation backbones that [TorchGeo](https://github.com/torchgeo/torchgeo) ships.

**What students learn (technical)**

- Semantic segmentation for multispectral imagery: band selection, reflectance scaling and per-band normalization, and why a training/inference mismatch silently ruins accuracy
- Cloud and cloud-shadow labels and per-class metrics (IoU, F1, balanced accuracy) on [CloudSEN12](https://cloudsen12.github.io/)
- Model compression: post-training int8 quantization and calibration, quantization-aware training, pruning, and their effect on thin-cloud accuracy ([TensorRT quantized types](https://docs.nvidia.com/deeplearning/tensorrt/latest/inference-library/work-quantized-types.html))
- Model export and graph compilation: [torch.export](https://docs.pytorch.org/docs/stable/export.html), [ONNX Runtime](https://onnxruntime.ai/) and [TensorRT](https://github.com/NVIDIA/TensorRT) engine building, and checking that an exported model matches the original
- Edge deployment: a zero-copy C++ or Rust inference pipeline, power modes, and the GPU and deep-learning accelerator on the [Jetson Orin Nano](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/nano-super-developer-kit/)
- Measurement: latency percentiles, throughput, and energy per image from on-board power rails, using MLPerf-style single-stream and offline scenarios ([MLPerf Inference](https://github.com/mlcommons/inference))
- A downlink budget: converting a cloud mask into bytes saved per orbit

**Track A: open source (TorchGeo)**

- *Work area, not a fixed issue list.* TorchGeo, the PyTorch library for geospatial datasets, samplers, transforms and pretrained models, is growing. Issues and pull requests not written by bots went from 145 (May–Jul 2026) to 241 (Aug–Oct), and issues alone from 22 to 38. On 2026-11-21, 107 of 121 open issues had no assignee, and 75 of those had no linked open pull request. New issues arrived at 1–24 a month from May to November. 37 pull requests from 17 authors without commit access were merged in Aug–Oct. New code needs unit tests, and new datasets need 100% test coverage with generated fake data, not real files ([contributing guide](https://docs.torchgeo.org/en/stable/user/contributing.html)). The guide also sets an AI policy: a human must understand every line, agentic AI is not allowed, and any AI use must be disclosed. The issues below are examples: pick yours in week 1, comment on the issue, and check the thread for earlier volunteers.
- *Example open, unassigned issues (2026-11-21):* [#2732 model exporting (.pt2)](https://github.com/torchgeo/torchgeo/issues/2732) · [#3224 Sentinel-2 datasets don't apply the PB 04.00 offset](https://github.com/torchgeo/torchgeo/issues/3224) · [#4070 SubstationDataModule normalizes Sentinel-2 data by 255](https://github.com/torchgeo/torchgeo/issues/4070) · [#3003 dynamic z-score normalization for sensor-agnostic models](https://github.com/torchgeo/torchgeo/issues/3003) · [#4067 download_url hangs forever when a download stalls](https://github.com/torchgeo/torchgeo/issues/4067)
- *Work:* take two or three issues to merged pull requests, choosing those on this project's path: export (#2732), Sentinel-2 reflectance scaling (#3224, #4070) and normalization (#3003). TorchGeo has no CloudSEN12 dataset class yet. Open an issue to propose one and, if maintainers agree, contribute it with fake test data and full coverage.
- *Deliverables:* merged pull requests with tests. For the scaling and normalization fixes, show the effect on cloud-segmentation accuracy before and after.

**Track B: self-contained**

- Train a baseline segmentation model (for example a U-Net with a small encoder) on CloudSEN12 for clear, thick cloud, thin cloud and cloud shadow.
- Compress it three ways: fp16, post-training int8 with calibration, and quantization-aware training with pruning. Track per-class IoU after each step.
- Export through torch.export or ONNX to a TensorRT engine and run it in a C++ or Rust pipeline on the Jetson, on the GPU and on the deep-learning accelerator where supported.
- Measure latency (p50/p95/p99), throughput and energy per image at two or more power modes. Then estimate the downlink saved for a sample orbit and acquisition plan.
- *Deliverables:* the open-source pipeline with tests; an accuracy, latency and energy table per model variant and power mode; the downlink estimate.

**Timeline**

1. Weeks 1–2: load CloudSEN12, train the baseline and set up the Jetson; pick issues (Track A).
2. Weeks 3–5: quantize and prune while tracking accuracy; reproduce the chosen issues with tests (Track A).
3. Weeks 6–8: export to TensorRT and build the C++ or Rust pipeline; fix issues (Track A).
4. Weeks 9–10: measure accuracy, latency and energy at several power modes.
5. Weeks 11–12: estimate the downlink saved; release code and write up.

**Industry benchmark.** [CloudSEN12](https://cloudsen12.github.io/) ([paper](https://www.nature.com/articles/s41597-022-01878-2)): expert-labeled Sentinel-2 cloud and cloud-shadow masks, the reference dataset for comparing cloud-detection methods. Report per-class IoU and F1 on its test split, including thin cloud and shadow. For latency and energy, follow [MLPerf Inference](https://github.com/mlcommons/inference) edge rules: single-stream latency percentiles and offline throughput, with energy measured over the same run. Report every result per power mode and per numeric precision.

**Team.** One student owns training and evaluation, one compression and export (plus the Track A fixes), and one the embedded pipeline and measurements. About 12–15 hours a week each.

**Who's hiring**

- *US:* [SpaceX](https://job-boards.greenhouse.io/spacex/jobs/8676015002), [Muon Space](https://job-boards.greenhouse.io/muonspace/jobs/5214201007)
- *India:* [NVIDIA](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/Senior-System-Software-Engineer--Deep-Learning-Accelerator-_JR2014631)
- *Indian startups in this area:* [Pixxel](https://siliconangle.com/2026/09/07/hyperspectral-satellite-startup-pixxel-nabs-100m-investment/), [GalaxEye](https://inc42.com/buzz/galaxeye-gets-%e2%82%b963-8-cr-rdi-support-for-multisensor-satellite-tech/)
- *Job listings, November 2026:* satellite: US 3,295, India 13,219 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: satellites and aerospace 1.8% → 2.4% and CUDA and GPU 1.8% → 2.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for edge-AI, onboard-processing and model-deployment roles. Barrier: medium (embedded deployment and honest measurement).
