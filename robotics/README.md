# Robot simulation and Sim2Real projects: student guide

As of 2026-11-21

Seven project specifications for teams of three students. Each project works in a growing open-source area of robot simulation and Sim2Real transfer for assembly: Isaac Lab, Newton, MuJoCo, MoveIt 2 or rosbag2. Sim2Real means moving a skill learned in simulation to a real robot. Each has two tracks: an open-source track that lands fixes upstream, and a self-contained track that needs no upstream merge. Each is measured against an industry benchmark. Five projects run for 12 weeks and two for 6 months. Projects 1 and 2 need a real robot cell, project 4 a servo bench, and project 7 runs on a laptop with no GPU.

## The problem worth solving

Small-part assembly is still mostly hand-programmed, and every product variant changes the task. Policies trained in GPU simulation now transfer to real arms without real-world training, but only when contact, motors and sensors are modelled well enough and the gap to reality is measured.

- **Contact-rich insertion must transfer.** Clearances are fractions of a millimeter and contact forces decide success, so physics engine choice, randomization ranges and generalization to unseen parts all matter (projects 1, 3, 5).
- **A simulation is only useful if its gap to reality is known.** A digital twin driven by the same ROS 2 stack as the real arm makes that gap measurable (project 2).
- **Motors have to be modelled, not assumed.** Friction, damping and controller gains fitted from real servo data decide whether a simulated arm moves like the real one (projects 4, 7).
- **Robot logs are multimodal and hard to use.** Streams at different rates must be aligned, segmented and triaged before anyone can learn from them (project 6).
- **Why open source.** Merged pull requests are public proof of skill, reviewed by the projects' own maintainers.

## Projects

1. [Contact-rich insertion on a real robot: force-aware policies from two physics engines](01-contact-rich-insertion.md) · 6 months · Advanced · robot arm with a 6-axis force/torque sensor, NIST Task Board 1 and a GPU workstation · Track A: Isaac Lab · NIST Task Board 1 (120 points, 32 trials)
2. [Digital twin of a robot cell: one ROS 2 stack for simulation and the real arm, and the measured gap](02-digital-twin.md) · 12 weeks · Intermediate · robot cell · Track A: MoveIt 2 · NIST Task Board 1
3. [Domain randomization for contact-rich insertion: fixed, wide and automatic ranges compared in Isaac Lab](03-domain-randomization.md) · 12 weeks · Intermediate · GPU · Track A: Isaac Lab · NIST Task Board 1 in Isaac Lab, AlphaNIST
4. [Differentiable actuator identification: fitting friction, damping and gains with gradients on the GPU](04-actuator-identification.md) · 12 weeks · Advanced · GPU and one servo bench · Track A: Newton · BAM mean absolute position error
5. [Generalist assembly policy: distilling specialists into one policy for unseen parts](05-generalist-assembly-policy.md) · 6 months · Advanced · GPUs · Track A: Isaac Lab · AutoMate and SRSA held-out success
6. [Robot log analytics on the GPU: synchronizing, segmenting and triaging multimodal demonstrations with Rust and CUDA](06-contact-analytics-engine.md) · 12 weeks · Advanced · GPU · Track A: rosbag2 · REASSEMBLE segmentation and failure-detection baselines
7. [Actuator models on a laptop: servo friction identification for MuJoCo on the CPU](07-actuator-models-laptop.md) · 12 weeks · Beginner to intermediate · laptop and one low-cost arm · Track A: MuJoCo · BAM mean absolute position error, SO-101 tracking error

Each project file lists what students learn, both tracks, a timeline, the benchmark, companies hiring in the US and India, and job-listing counts.

## Hardware

- **Robot cell (1, 2):** a Franka Research 3 or Universal Robots UR3e or UR5e, an Intel RealSense camera and a laser-cut NIST Task Board 1. Project 1 adds a 6-axis force/torque sensor.
- **GPU (2, 3, 5):** Isaac Sim needs a GeForce RTX 4080 16 GB or better, or a cloud L4 or A10. Project 5 shares two or three such GPUs across the team. A MuJoCo twin in project 2 runs on any GeForce RTX with 8 GB.
- **GPU, 8 GB or more (4, 6):** any GeForce RTX, 20-series or newer, laptops included. Project 4 adds one servo on a pendulum bench (Dynamixel MX-64 or MX-106, or Feetech STS3215); project 6 needs disk space for the 54.8 GiB REASSEMBLE archive.
- **Laptop, no GPU (7):** plus one low-cost SO-101 arm.

## Getting started

1. **Pick issues in week 1.** Example issues in each project were open and unassigned on 2026-11-21. They are examples; choose current ones with the maintainers.
2. **Check each project's contribution rules.** Some projects require signed-off commits under the DCO.
3. **Talk to maintainers first.** Propose the design on an issue before writing code, so a maintainer expects the pull request.

## How hiring managers will judge the work

- **Bring:** merged pull requests with your names, simulation and real-robot results with the exact command to reproduce them, and a short video of a real run, including a failure.
- **Prepare to explain:** where your simulation differs from the real robot, how you measured that gap, and how many trials your success rate rests on.
