# Space systems projects: student guide

As of 2026-11-21

Six project specifications for teams of three students, each 12 weeks. Each project works in a growing open-source area of spacecraft software: flight software, spacecraft simulation, astrodynamics, time-series forecasting and Earth-observation machine learning. Each has two tracks: an open-source track that lands fixes upstream, and a self-contained track that needs no upstream merge. Each is measured against an industry benchmark. Five projects run on a laptop; project 5 needs a Jetson Orin Nano. The `hex20/` folder holds the original partner problem statements for reference.

## The problem worth solving

A satellite has to stay in contact, stay powered, avoid collisions and know where it points, with operators who cannot watch every channel. Satellite operators, ground-station networks and Earth-observation companies hire for each of these jobs.

- **Links and power set what a satellite can do.** A tumbling satellite drops its link even during a valid pass, and payloads compete for limited solar and battery power (projects 1, 2).
- **Operations must be automated.** Close-approach warnings arrive daily and thousands of telemetry channels need watching, so collision-avoidance decisions and anomaly triage are standing operations functions (projects 3, 4).
- **Compute and estimation on board.** Filtering cloudy images before downlink and fusing attitude sensors both run on power-limited hardware (projects 5, 6).
- **Why open source.** Merged pull requests are public proof of skill, reviewed by the projects' own maintainers.

## Projects

1. [Communication link performance under tumbling: link budgets for a spinning satellite and flight software that survives the drop-outs](01-tumbling-comms-link.md) · Intermediate · laptop · Track A: F´ · NASA GMAT pass times, ITU-Rpy, Basilisk linkBudget
2. [Multi-payload power scheduling: optimal and learned schedules under battery and solar limits](02-payload-power-scheduling.md) · Intermediate · laptop · Track A: Basilisk and bsk_rl · solver optimality gap, bsk_rl benchmark suite
3. [Conjunction assessment and collision-avoidance planning](03-conjunction-assessment.md) · Advanced · laptop · Track A: Tudat · ESA Collision Avoidance Challenge, NASA CARA tools
4. [Telemetry anomaly detection for satellite operations](04-telemetry-anomaly-detection.md) · Beginner to intermediate · laptop, workstation or cloud GPU for full runs · Track A: Darts · ESA-ADB
5. [Onboard AI for Earth observation: cloud detection on a Jetson Orin Nano](05-onboard-ai-earth-observation.md) · Intermediate · Jetson Orin Nano · Track A: TorchGeo · CloudSEN12, MLPerf Inference edge rules
6. [Attitude determination with sensor fusion: a multiplicative EKF for a small satellite](06-attitude-determination.md) · Intermediate · laptop · Track A: Basilisk, with PX4 EKF2 as a second target · NASA small-spacecraft GNC pointing figures

Each project file lists what students learn, both tracks, a timeline, the benchmark, companies hiring in the US and India, and job-listing counts.

## Hardware

- **Laptop (1, 2, 3, 6):** all tools and data run locally.
- **Laptop plus workstation (4):** a laptop handles channel subsets; ESA-ADB's full pipeline recommends 64 GB of RAM, 512 GB of disk and an NVIDIA GPU, so run it on a lab workstation or cloud GPU.
- **Jetson Orin Nano (5):** the model is trained on Sentinel-2 data, then compressed and run on the Jetson.

## Getting started

1. **Pick issues in week 1.** Example issues in each project were open and unassigned on 2026-11-21. They are examples; choose current ones with the maintainers.
2. **Check each project's contribution rules.** Some projects set rules on AI-assisted code; read each project's contributing guide and AI policy.
3. **Talk to maintainers first.** Comment on the issue before writing code, so a maintainer expects the pull request.

## How hiring managers will judge the work

- **Bring:** merged pull requests with your names, results against the reference tool or benchmark with the exact command to reproduce them, and a short write-up of what did not work.
- **Prepare to explain:** how you checked your numbers against an independent tool, and what your system does when a sensor, a pass or a tracking update is missing.
