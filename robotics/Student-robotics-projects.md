# Sim2Real projects for robotic assembly: student guide

As of 2026-11-09

Each issue link is labeled **Direct** (part of the project work), **Related** (the same code or tool the project uses) or **Starter** (a first contribution to that codebase).

This guide contains seven project specifications for teams of three students. Sim2Real means moving a skill learned in simulation to a real robot; Real2Sim means building a simulation from measurements of a real robot cell. The projects are built on NIST assembly benchmarks and NVIDIA's current Sim2Real tools. Five run for 12 weeks and two run for 6 months; one project of each length needs a real robot cell, and project 7 needs no GPU. The projects are listed in order of how closely they match a robotics simulation engineer role.

## The problem worth solving

Robotic assembly is the standard industrial test for Sim2Real: parts must fit within fractions of a millimeter, contact forces decide success, and every product variant changes the task.

- **Why it is hard.** Hand-programming each variant does not pay off in factories that build many product variants in small volumes. NIST designed its assembly task boards to measure robot performance on this kind of work ([Frontiers 2022](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.999348/full)).
- **What changed.** Policies trained in GPU simulation now transfer to real robots without real-world training. NVIDIA moved a gear-assembly policy from Isaac Lab to a UR10e arm with no real-robot training ([NVIDIA](https://developer.nvidia.com/blog/bridging-the-sim-to-real-gap-for-industrial-robotic-assembly-applications-using-nvidia-isaac-lab/)). AutoMate's specialist policies reached 86.5% real success across 20 assemblies and its generalist reached 84.5% ([arXiv 2407.08028](https://arxiv.org/abs/2407.08028)).
- **The skills in demand.** Robotics simulation roles ask for digital twins, domain randomization, system identification, sensor models, and MuJoCo, Isaac Sim/Lab, URDF/MJCF/USD and ROS 2 (for example [Drift's founding simulation engineer posting](https://radiancefields.com/job-board/founding-robotics-simulations-engineer-drift-dc6ec157)). Each project trains a subset of these on a public benchmark.

## At a glance

Each project is independent and sized for three students. Each project is measured against a published result: NIST task boards, NVIDIA's Isaac Lab baselines, AutoMate, BAM, or REASSEMBLE, a public dataset of 4,551 real assembly demonstrations with force/torque (F/T) data recorded on NIST Task Board 1 ([arXiv 2502.05086](https://arxiv.org/abs/2502.05086), [data](https://researchdata.tuwien.ac.at/records/0ewrv-8cb44)).

| Project | Duration | Difficulty | Hardware | GPU stack | Headline result |
| --- | --- | --- | --- | --- | --- |
| 1. Contact-rich insertion on a real robot | 6 months | Advanced | Robot cell and F/T sensor | Isaac Lab (PhysX, Newton) | Real NIST Task Board 1 score per physics engine |
| 2. Digital twin of a robot cell | 12 weeks | Intermediate | Robot cell | CUDA point clouds, cuRobo, Gaussian splatting | Measured Sim2Real gap; real NIST score |
| 3. Domain randomization study | 12 weeks | Intermediate | GPU only | Isaac Lab, Warp kernels | Held-out success per randomization strategy |
| 4. Differentiable actuator identification | 12 weeks | Advanced | GPU and one servo | NVIDIA Warp, Newton | Prediction error compared with BAM and Isaac Lab actuator models |
| 5. Generalist assembly policy | 6 months | Advanced | GPU only | Isaac Lab (AutoMate), Newton | Success on held-out assemblies compared with SRSA |
| 6. Rust and CUDA contact-analytics engine | 12 weeks | Advanced | GPU only | Rust, CUDA through cudarc | Speedup over Python; segmentation compared with REASSEMBLE baselines |
| 7. Actuator models on a laptop | 12 weeks | Beginner to intermediate | Laptop and SO-101 arm, no GPU | None (MuJoCo and BAM on CPU) | Real and simulated SO-101 tracking with fitted models |

### Project 1 — Contact-rich insertion on a real robot

**6 months · robot cell and force/torque sensor.** Train peg, gear and nut-and-bolt insertion policies on Isaac Lab's PhysX and Newton physics backends, transfer both to a real arm, and score them on NIST Task Board 1.

**Difficulty:** Advanced · **Skills to start:** Python, PyTorch, reinforcement learning basics, ROS 2 and Linux.

**Why it is worth solving.** NVIDIA moved a gear-assembly policy from Isaac Lab to a UR10e arm with no real-robot training ([NVIDIA](https://developer.nvidia.com/blog/bridging-the-sim-to-real-gap-for-industrial-robotic-assembly-applications-using-nvidia-isaac-lab/)), and AutoMate's specialist policies reached 86.5% real success across 20 assemblies and its generalist reached 84.5% ([arXiv 2407.08028](https://arxiv.org/abs/2407.08028)). Each result used one physics engine, so a team choosing a stack rarely finds a side-by-side measurement of how policies from different engines transfer on the same task and robot. Isaac Lab 3.0 now offers PhysX and Newton behind one task API ([transfer guide](https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/transfer_policies_between_physx_and_newton.html)). Task Board 1 is NIST's standard benchmark for this kind of insertion ([benchmark](https://www.nist.gov/document/benchmark-nist-assembly-task-board)).

**Hardware and tools**

- Arm: Franka Research 3, since Isaac Lab's Forge tasks are set up for a Franka arm; a UR3e or UR5e from Universal Robots (UR) works but means porting the robot. Intel RealSense D405 camera
- 6-axis force/torque sensor: ATI Mini45 or Bota Systems SensONE
- A Task Board 1 with its pegs, gears, nuts and bolts; a workstation with a gaming GPU (GeForce RTX 4080 16 GB or better) (the [Isaac Sim minimum](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html); see Hardware and tools for cheaper 16 GB cards), or a cloud L4 or A10
- [Isaac Lab](https://github.com/isaac-sim/IsaacLab), [Newton](https://github.com/newton-physics/newton), [NVIDIA Warp](https://github.com/NVIDIA/warp), [ros2_control](https://github.com/ros-controls/ros2_control)

**Timeline**

1. Month 1: build the board and cell; set up force/torque logging in ROS 2; build the simulated cell; complete hand-eye calibration.
2. Month 2: start from Isaac Lab's force-aware peg, gear and nut tasks (`IsaacContrib-Forge-PegInsert-Direct`, `-GearMesh-Direct` and `-NutThread-Direct`) and reproduce their published results.
3. Month 3: the Forge tasks declare only PhysX at Isaac Lab 3.0, so add a Newton (MuJoCo-Warp) preset to them, following Isaac Lab's backend presets, and offer it upstream as a PR.
4. Month 4: train a policy on each backend with domain randomization over alignment and obstructions, and with failure recovery; run Isaac Lab's four-way PhysX↔Newton train-and-deploy matrix in simulation ([transfer guide](https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/transfer_policies_between_physx_and_newton.html)).
5. Month 5: run Sim2Real trials, at least 20 per task for each backend's policy; run the Task Board 1 protocol and score it.
6. Month 6: test held-out conditions (a new clearance and a new part); release the environments; draft a paper.

**Team.** One student owns the cell, ROS 2 and real trials, one the simulated tasks and the Newton preset, and one the policies, training and NIST scoring. Each student spends about 15–20 hours a week, plus lab sessions.

**Deliverables.** A Newton preset for the Forge tasks; a policy trained on each backend; the PhysX↔Newton transfer matrix; the real Task Board 1 score for each policy; success, accuracy and cycle time in simulation and on the robot; a paper draft.

**Codebase and possible PRs.** [Newton](https://github.com/newton-physics/newton), [Isaac Lab](https://github.com/isaac-sim/IsaacLab) · **Related:** [Newton #4756 nearly coincident capsule-box contacts](https://github.com/newton-physics/newton/issues/4756) · **Related:** [Isaac Lab #8850 Factory peg-insertion hole diameter](https://github.com/isaac-sim/IsaacLab/issues/8850)

**Agentic version (Rust + MCP)**

- A Rust force/torque driver and logger enforces force limits in code, next to the hardware.
- An AI agent schedules evaluation trials and summarizes failures through [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol/rust-sdk) tools. Every motion passes the Rust safety layer and needs human approval.
- Result: trials completed with zero safety violations, and lab hours saved compared with running the trials by hand.

**Role coverage**

- Covers the core of a typical robotics simulation engineer posting: insertion environments in Isaac Lab with PhysX and Newton; arm, camera and force/torque integration in ROS 2; domain randomization, variations and failure recovery; Sim2Real success, accuracy and cycle time.

### Project 2 — Digital twin of a robot cell

**12 weeks · robot cell.** Build a digital twin of a real arm, camera and NIST Task Board 1, drive the simulation and the robot from the same ROS 2 stack, fit camera and depth noise models, and measure where the twin and the real cell differ.

**Difficulty:** Intermediate · **Skills to start:** Python, ROS 2, Linux and camera geometry; C++ or CUDA helps.

**Why it is worth solving.** This is the daily work of a digital-twin team: converting CAD into simulation assets, calibrating the camera and hand-eye transform, modeling sensors, and then showing how closely the twin predicts the real cell. Simulation roles name exactly these skills, with URDF, MJCF and USD, ROS 2 and sensor models ([Drift posting](https://radiancefields.com/job-board/founding-robotics-simulations-engineer-drift-dc6ec157)). Camera-based twins built with Gaussian splatting are an active research area ([RoboGSim, arXiv 2411.11839](https://arxiv.org/abs/2411.11839); [arXiv 2510.10637](https://arxiv.org/abs/2510.10637); [arXiv 2601.03200](https://arxiv.org/abs/2601.03200)). cuRobo is NVIDIA's GPU motion-generation library for robot arms ([cuRobo](https://github.com/NVlabs/curobo)).

**Hardware and tools**

- Arm: Universal Robots UR3e or UR5e, or Franka Research 3, with a parallel gripper
- Camera: Intel RealSense D405 or D435 ([librealsense](https://github.com/IntelRealSense/librealsense))
- A laser-cut [NIST Task Board 1](https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly); a workstation with a gaming GPU (GeForce RTX 4080 16 GB or better) (the [Isaac Sim minimum](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html); see Hardware and tools for cheaper 16 GB cards), or a cloud L4 or A10 for an Isaac Sim twin, or any gaming GPU (NVIDIA GeForce RTX, 20-series or newer) with 8 GB of VRAM or more, including laptop GPUs for a MuJoCo twin
- [ros2_control](https://github.com/ros-controls/ros2_control), [MoveIt 2](https://github.com/moveit/moveit2), [easy_handeye2](https://github.com/marcoesposito1988/easy_handeye2), [CoACD](https://github.com/SarahWeiii/CoACD) for collision meshes, and [cuRobo](https://github.com/NVlabs/curobo). cuRobo v2 shipped in v0.8.0 (April 2026) with a changed API, and v0.9.0 (November 2026) is its faster release ([releases](https://github.com/NVlabs/curobo/releases)); use v2 from the start.
- Isaac Sim or MuJoCo as the twin; a custom CUDA kernel for depth-to-point-cloud conversion and GPU iterative closest point (ICP) registration

**Timeline**

1. Week 1: set up the cell, safety systems and ROS 2.
2. Weeks 2–3: convert CAD to convex hulls and then to URDF, MJCF and USD (robot and scene description files); calibrate camera intrinsics and the hand-eye transform.
3. Week 4: make one launch setup drive both the simulation and the robot; add cuRobo planning.
4. Weeks 5–6: fit camera and depth noise models to real frames.
5. Week 7: use CUDA point clouds and GPU ICP to measure the pose error of the board between the twin and the real cell.
6. Week 8: measure the depth-noise and image error between twin and camera on held-out views; a Gaussian-splat scan of the cell is a stretch goal.
7. Weeks 9–11: run Sim2Real trials, at least 20 per condition, across alignment offsets, lighting changes and an obstruction; measure success, accuracy and cycle time in simulation and on the robot; score on Task Board 1.
8. Week 12: produce overlay video and gap plots, and release the code.

**Team.** One student owns assets, the twin and the splat; one ROS 2, sensors and planning; and one the Sim2Real trials and analysis. Each student spends about 12–15 hours a week, plus scheduled lab sessions.

**Deliverables.** The twin pipeline as scripts; the measured Sim2Real gap; the error between simulated and real sensor images; the real NIST Task Board 1 score; the speedup of the CUDA point-cloud and ICP code over a CPU version.

**Codebase and possible PRs.** [cuRobo](https://github.com/NVlabs/curobo), [ros-mcp-server](https://github.com/robotmcp/ros-mcp-server) · **Starter:** [cuRobo #735 URDF continuous joint fails to load](https://github.com/NVlabs/curobo/issues/735) · **Starter:** [ros-mcp-server #397 concurrent action goals mix results](https://github.com/robotmcp/ros-mcp-server/issues/397) · **Starter:** [ros-mcp-server #395 failures reported as success](https://github.com/robotmcp/ros-mcp-server/issues/395)

**Agentic version (Rust + MCP)**

- Rust ROS 2 nodes ([rclrs](https://github.com/ros2-rust/ros2_rust)) run the force and speed safety watchdog and the trial logging, where memory safety matters most.
- An AI agent runs the trial campaign through limited [MCP](https://github.com/modelcontextprotocol/rust-sdk) tools: run a trial, fetch the result, and compare the twin with reality. Hard limits stay in Rust, and each motion needs human approval. A comparable open-source tool is [ros-mcp-server](https://github.com/robotmcp/ros-mcp-server). As its documentation advises, restrict the server's network access.
- Result: trials completed with zero safety violations, and lab hours saved compared with running the trials by hand.

**Role coverage**

- Covers: turning CAD and images into assets; arm, gripper and camera integration with ROS 2, URDF, MJCF and USD; Isaac Sim and MuJoCo; sensor modeling; Gaussian splatting; variations; Sim2Real success, accuracy and cycle time.
- Gaps: no policy training and no physics parameter identification (project 4 covers the latter).

### Project 3 — Domain randomization study

**12 weeks · GPU only.** Train a Task Board 1 insertion policy in Isaac Lab and compare randomization strategies (fixed ranges, wider ranges, and a curriculum that widens them as the policy improves) on held-out conditions.

**Difficulty:** Intermediate · **Skills to start:** Python, PyTorch and reinforcement learning basics (PPO).

**Why it is worth solving.** Domain randomization is the standard way to make policies trained in simulation work on real robots. NVIDIA's gear assembly on a UR10e, which needed no real-robot training, randomized joint friction, damping, controller gains and observation noise ([NVIDIA](https://developer.nvidia.com/blog/bridging-the-sim-to-real-gap-for-industrial-robotic-assembly-applications-using-nvidia-isaac-lab/)), building on IndustReal ([arXiv 2305.17110](https://arxiv.org/abs/2305.17110)). How wide the ranges should be, and whether a curriculum helps, is usually decided by trial and error; a careful comparison on a standard benchmark teaches the method and produces a reusable result.

**Hardware and tools**

- One GPU per student: a gaming GPU (GeForce RTX 4080 16 GB or better) (the [Isaac Sim minimum](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html); see Hardware and tools for cheaper 16 GB cards), or a cloud L4 or A10
- [Isaac Lab](https://github.com/isaac-sim/IsaacLab) on [Isaac Sim](https://github.com/isaac-sim/IsaacSim); [IndustRealLib](https://github.com/NVlabs/industreallib) as the reference implementation
- [NVIDIA Warp](https://github.com/NVIDIA/warp) for reward and observation kernels across thousands of parallel environments

**Timeline**

1. Weeks 1–2: reproduce an Isaac Lab assembly baseline to within a few points of its published success rate.
2. Weeks 3–4: model the Task Board 1 parts; import the robot from URDF.
3. Weeks 5–7: train with fixed, wider and curriculum randomization over physics and sensor noise, across alignment offsets.
4. Week 8: if the task has no Newton preset, add one; then run Isaac Lab's four-way PhysX↔Newton train-and-deploy matrix ([transfer guide](https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/transfer_policies_between_physx_and_newton.html)) as a stand-in for the reality gap, as PolySim does across simulators ([arXiv 2510.01708](https://arxiv.org/abs/2510.01708)).
5. Week 9: measure which randomized parameters matter most by removing them one at a time.
6. Weeks 10–11: run perturbation and failure-recovery tests on held-out parts; deploy the best and worst policies in one borrowed session on a real arm (see the footnote), since employers judge transfer by real task success.
7. Week 12: deliver the report, checkpoints and video.

Stretch goal: a camera-based policy with visual randomization in Isaac Sim Replicator (lighting, materials and obstructions); it needs more GPU memory.

**Team.** One student owns the environment and assets, one reinforcement learning (RL) training, and one randomization and evaluation. Each student spends about 12–15 hours a week.

**Deliverables.** Held-out success for each randomization strategy, across the PhysX↔Newton matrix and in one real-arm session; the parameters that matter most; reproducible training scripts.

**Codebase and possible PRs.** [Isaac Lab](https://github.com/isaac-sim/IsaacLab) · **Related:** [#8874 FORGE policy loses linear velocity](https://github.com/isaac-sim/IsaacLab/issues/8874) · **Related:** [#8850 Factory peg-insertion hole diameter](https://github.com/isaac-sim/IsaacLab/issues/8850)

**Agentic version (MCP, Python)**

- An AI agent reads failure analytics and proposes the next randomization change through [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) tools, and a training run checks each change.
- Result: held-out success with agent-tuned and with hand-tuned randomization.

**Role coverage**

- Covers: Isaac Sim environments for assembly; URDF; domain randomization over physics, sensors, alignment and obstructions; cross-engine transfer; failure recovery.
- Gaps: no ROS 2.

### Project 4 — Differentiable actuator identification

**12 weeks · GPU and one servo bench.** Identify servo actuator models (Coulomb, viscous and Stribeck friction, damping and controller gains) from trajectories recorded on a real servo with gradients from a differentiable simulator, compare them with black-box search, and benchmark them against BAM's published models and Isaac Lab's built-in actuator models.

**Difficulty:** Advanced · **Skills to start:** Python, numerical optimization and rigid-body dynamics basics.

**Why it is worth solving.** Actuators are a known Sim2Real gap: ANYmal's policies transferred to the real robot only after a learned actuator model was added ([Hwangbo et al. 2019](https://arxiv.org/abs/1901.08652)). BAM (Better Actuator Models) showed that extended friction models predict real servos far better than the default models in most simulators ([ICRA 2025, arXiv 2410.08650](https://arxiv.org/abs/2410.08650); [BAM](https://github.com/Rhoban/bam)). Newton has open requests and a pull request for these models ([#5220](https://github.com/newton-physics/newton/issues/5220), [#4397](https://github.com/newton-physics/newton/issues/4397), [PR #4504](https://github.com/newton-physics/newton/pull/4504)), so the work can land upstream.

**Hardware and tools**

- One GPU per student: any gaming GPU (NVIDIA GeForce RTX, 20-series or newer) with 8 GB of VRAM or more, including laptop GPUs
- [NVIDIA Warp](https://github.com/NVIDIA/warp) for CUDA kernels written in Python; [Newton](https://github.com/newton-physics/newton), a GPU simulator built on Warp. Gradients come from Newton's differentiable solvers (its `diffsim` examples use the semi-implicit solver), not from its MuJoCo Warp backend, which is not yet differentiable ([MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp))
- [MuJoCo](https://github.com/google-deepmind/mujoco); [BAM](https://github.com/Rhoban/bam) for published servo models; [Isaac Lab actuator models](https://isaac-sim.github.io/IsaacLab/main/source/api/lab/isaaclab.actuators.html) as baselines; [pycma](https://github.com/CMA-ES/pycma) for the covariance matrix adaptation evolution strategy (CMA-ES); [mjlab](https://github.com/mujocolab/mjlab) as a further baseline
- A ROBOTIS Dynamixel MX-64 or MX-106 servo on a pendulum bench, as in the BAM paper, and a Feetech STS3215, the servo in the low-cost [SO-101](https://github.com/TheRobotStudio/SO-ARM100) arm, for which BAM also ships a model

**Timeline**

1. Weeks 1–2: build the pendulum bench and record trajectories; reproduce BAM's identification for the same servo.
2. Weeks 3–4: model the servos in MJCF and in Newton; confirm that gradients flow through a jointed model, since Newton documents only basic differentiability for its semi-implicit and Featherstone solvers ([solvers](https://newton-physics.github.io/newton/latest/solvers/index.html)).
3. Weeks 5–7: fit friction, damping and gains with CMA-ES, and then with Warp gradients and custom loss kernels.
4. Weeks 8–9: validate on held-out trajectories; reproduce BAM's 2-joint arm test; compare with Isaac Lab's ideal PD, DC motor and actuator network models; then test the identified STS3215 model in closed loop on an SO-101 through [LeRobot](https://github.com/huggingface/lerobot).
5. Weeks 10–11: report where gradients fail (stick-slip, backlash) and measure GPU throughput.
6. Week 12: release the identification toolkit and the report; contribute to Newton #5220, building on PR #4504 rather than duplicating it.

**Team.** One student owns the models and assets, one the differentiable fitting, and one evaluation and baselines. Each student spends about 12–15 hours a week.

**Deliverables.** An open-source identification toolkit; torque and trajectory prediction error for each actuator model; the cost and failure cases of gradient-based and black-box fitting.

**Codebase and possible PRs.** [Newton](https://github.com/newton-physics/newton), [BAM](https://github.com/Rhoban/bam) · **Direct:** [Newton #5220 BAM friction models for actuators](https://github.com/newton-physics/newton/issues/5220) · **Related:** [Newton #4397 modular BAM actuators, friction and backlash](https://github.com/newton-physics/newton/issues/4397) · **Related:** [Newton PR #4504 BAM drive and backlash support](https://github.com/newton-physics/newton/pull/4504)

**Agentic version (MCP, Python)**

- Wrap fitting and evaluation as tools with the [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), and let an AI agent choose which trajectories to record next.
- Result: the prediction error against the number of trajectories used, for the agent's choice and for random choice.

**Role coverage**

- Covers: system identification; actuator and friction modeling; MuJoCo, MJCF and Newton; differentiable simulation; contributing to an open-source simulator.
- Gaps: no ROS 2 and no full robot cell.

### Project 5 — Generalist assembly policy

**6 months · GPU only.** Train specialist assembly policies on AutoMate's 100 assemblies in Isaac Lab, distill them into one generalist, and measure how well it assembles parts it never trained on, against SRSA's published results.

**Difficulty:** Advanced · **Skills to start:** Python, PyTorch, reinforcement and imitation learning, multi-GPU training.

**Why it is worth solving.** One policy that handles many parts makes automation more economical for factories that build many product variants. AutoMate's specialists reached 86.5% real success across 20 assemblies and its generalist 84.5% ([arXiv 2407.08028](https://arxiv.org/abs/2407.08028)), and its specialist assembly and disassembly tasks ship in Isaac Lab (`IsaacContrib-AutoMate-Assembly-Direct`); the generalist code does not. SRSA (ICLR 2025) retrieves and adapts specialist skills for assemblies not seen in training, and its code is released ([arXiv 2503.04538](https://arxiv.org/abs/2503.04538), [code](https://github.com/NVlabs/SRSA)). Unseen parts are the open question, and both papers give numbers to beat.

**Hardware and tools**

- Two or three GPUs for the team: a gaming GPU (GeForce RTX 4080 16 GB or better) (the [Isaac Sim minimum](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html); see Hardware and tools for cheaper 16 GB cards), or a cloud L4 or A10
- [Isaac Lab](https://github.com/isaac-sim/IsaacLab) with its AutoMate tasks and assembly set; [Newton](https://github.com/newton-physics/newton) as a second backend
- [IndustRealLib](https://github.com/NVlabs/industreallib) as the specialist reference

**Timeline**

1. Month 1: reproduce AutoMate specialists for a few assemblies in Isaac Lab.
2. Month 2: set up SRSA's released code and its split into training and held-out assemblies, and reproduce its held-out baseline.
3. Month 3: train specialists for all training assemblies.
4. Month 4: distill a generalist with behavior cloning, then fine-tune it with DAgger (dataset aggregation) and RL, following AutoMate.
5. Month 5: evaluate on held-out assemblies against SRSA, zero-shot and with the same fine-tuning budget per assembly, since SRSA fine-tunes on each unseen task; test one change aimed at unseen parts, such as part-geometry features.
6. Month 6: if a Newton preset exists for the AutoMate task, re-run the evaluation on Newton; release the code; draft a workshop paper (IROS or ICRA workshops).

**Team.** One student owns the specialists and training infrastructure, one the generalist, and one evaluation and baselines. Each student spends about 15–20 hours a week.

**Deliverables.** A generalist policy; success on training and held-out assemblies compared with specialists and with SRSA; a paper draft.

**Codebase and possible PRs.** [Isaac Lab](https://github.com/isaac-sim/IsaacLab) · **Related:** [Isaac Lab #8874 FORGE policy loses linear velocity](https://github.com/isaac-sim/IsaacLab/issues/8874)

**Agentic version (MCP, Python)**

- An AI agent manages the queue of specialist and generalist training runs through [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) tools. This is operational help rather than a research result.

**Role coverage**

- Covers: Isaac Lab assembly environments; large-scale RL; policy distillation; generalization to unseen parts; a second physics backend.
- Gaps: no ROS 2.

### Project 6 — Rust and CUDA contact-analytics engine

**12 weeks · GPU only.** Build a Rust library with CUDA kernels that synchronizes REASSEMBLE's sensor streams, segments each demonstration into task phases, and finds where failed runs went wrong, at GPU speed.

**Difficulty:** Advanced · **Skills to start:** Rust or C++, CUDA basics and Python.

**Why it is worth solving.** Robot fleets produce multimodal logs faster than Python tools can analyze them. Safe Rust prevents buffer overruns and use-after-free errors in the host code; the CUDA kernels are not covered by these checks. The analytics become tools that AI agents can call through MCP. ROS 2 now has an official Rust client library, rclrs ([ros2_rust](https://github.com/ros2-rust/ros2_rust)). GPU programming from Rust is new: the Rust-CUDA project restarted in 2025 and is still at an early stage ([rust-cuda](https://github.com/rust-gpu/rust-cuda)), so kernels go through [cudarc](https://github.com/chelsea0x3b/cudarc) first. Job postings name CUDA, Python and ROS 2 rather than Rust, which is why the project ends with a ROS 2 node and Python bindings.

**Hardware and tools**

- One GPU per student: any gaming GPU (NVIDIA GeForce RTX, 20-series or newer) with 8 GB of VRAM or more, including laptop GPUs
- Rust with [cudarc](https://github.com/chelsea0x3b/cudarc) (CUDA C++ kernels); [Rust-CUDA](https://github.com/rust-gpu/rust-cuda) as a stretch goal
- [PyO3](https://github.com/PyO3/pyo3) for Python bindings; [rclrs](https://github.com/ros2-rust/ros2_rust) for a ROS 2 node
- [rmcp](https://github.com/modelcontextprotocol/rust-sdk), the official Rust MCP SDK, to expose the analytics as tools that AI agents can call
- [REASSEMBLE](https://researchdata.tuwien.ac.at/records/0ewrv-8cb44) data and its phase labels

**Timeline**

1. Weeks 1–2: write a Rust reader for REASSEMBLE, and run a short trial of cudarc and Rust-CUDA to confirm the toolchain.
2. Weeks 3–5: write GPU kernels for stream synchronization and resampling, and segment each demonstration into REASSEMBLE's labeled actions (pick, insert, remove and place).
3. Weeks 6–8: write a batched dynamic-time-warping kernel to compare runs; validate the segmentation against REASSEMBLE's labels.
4. Weeks 9–10: add PyO3 bindings and an rclrs node that streams analytics live; benchmark against NumPy/SciPy and against CPU-only Rust.
5. Week 11: train a success and failure classifier on extracted features (4,035 successful and 516 failed demonstrations); build an MCP server so that an AI agent can triage failed runs, scored against the labels.
6. Week 12: publish the crate, benchmarks and write-up.

**Team.** One student owns the Rust data layer, one the CUDA kernels, and one the bindings, ROS 2 node and benchmarks. Each student spends about 12–15 hours a week; the first three weeks have a steep learning curve.

**Deliverables.** An open-source Rust crate with Python bindings, a ROS 2 node and an MCP server; measured speedups, including all-pairs dynamic time warping where the GPU matters most; segmentation accuracy and failure detection compared with REASSEMBLE's published baselines (DiffAct: 61.5% accuracy, F1@50 44.1%; ConditionNET: 96% accuracy, [arXiv 2502.05086](https://arxiv.org/abs/2502.05086)); the agent's triage accuracy on failed runs, scored against the labels. A comparable published tool that uses MCP over robot data is the [ROSBag MCP Server (arXiv 2511.03497)](https://arxiv.org/abs/2511.03497).

**Codebase and possible PRs.** [cudarc](https://github.com/chelsea0x3b/cudarc), [ros-mcp-server](https://github.com/robotmcp/ros-mcp-server) · **Starter:** [cudarc #586 occupancy API accepts wrong parameters](https://github.com/chelsea0x3b/cudarc/issues/586) · **Starter:** [cudarc #603 wrong cuBLAS picked at load time](https://github.com/chelsea0x3b/cudarc/issues/603) · **Starter:** [ros-mcp-server #403 mock rosbridge server for tests](https://github.com/robotmcp/ros-mcp-server/issues/403)

**Role coverage**

- Covers: ROS 2 integration; force/torque, joint and camera sensor data; GPU and Rust infrastructure for robot logs.
- Gaps: little simulation building. It suits robotics data and infrastructure roles best, and it is the weakest fit for a simulation engineer role.

### Project 7 — Actuator models on a laptop (no GPU)

**12 weeks · laptop only, no GPU · one low-cost arm.** Identify extended friction models for the Feetech STS3215 servo with BAM's fitting pipeline, use them in MuJoCo on the CPU, and show that a simulated SO-101 arm with the fitted models tracks the real arm better than MuJoCo's default friction.

**Difficulty:** Beginner to intermediate · **Skills to start:** Python, basic mechanics (torque, friction) and servo wiring.

**Why it is worth solving.** Simulators such as MuJoCo model servo friction as Coulomb plus viscous, which BAM's authors call too simple for Stribeck, load-dependent and quadratic effects ([BAM](https://github.com/Rhoban/bam), [ICRA 2025, arXiv 2410.08650](https://arxiv.org/abs/2410.08650)). BAM's library has only its simplest model for the STS3215, and users have asked for more ([BAM #13](https://github.com/Rhoban/bam/issues/13)). The STS3215 drives the low-cost SO-101 arm ([open design](https://github.com/TheRobotStudio/SO-ARM100)), so a better model helps everyone who trains SO-101 policies in simulation. Actuator models are a known Sim2Real gap ([Hwangbo et al. 2019](https://arxiv.org/abs/1901.08652)).

**Hardware and tools**

- Any laptop; no GPU. BAM fits models with Optuna on the CPU, and MuJoCo runs on the CPU
- An SO-101 arm kit, $271.99–$277.99 at [Seeed Studio](https://www.seeedstudio.com/SO-ARM101-Low-Cost-AI-Arm-Kit-p-6426.html), and one spare STS3215 on a pendulum bench
- [BAM](https://github.com/Rhoban/bam), [MuJoCo](https://github.com/google-deepmind/mujoco), the SO-101 model in [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie/tree/main/robotstudio_so101), [LeRobot](https://github.com/huggingface/lerobot)

**Timeline**

1. Weeks 1–2: build the arm and the pendulum bench; install BAM; reproduce BAM's published STS3215 model.
2. Weeks 3–4: record pendulum trajectories under several loads and speeds.
3. Weeks 5–7: fit BAM's extended friction models to the recordings and compare them on held-out trajectories.
4. Week 8: load the fitted models into the MuJoCo SO-101 with BAM's MuJoCo API.
5. Weeks 9–10: run the same commands on the real and the simulated arm; compare joint tracking with MuJoCo's default friction, BAM's published model and the fitted models.
6. Week 11: replay a LeRobot policy or a scripted pick-and-place in both and compare outcomes.
7. Week 12: contribute the fitted models to BAM; release the code and report.

**Team.** One student owns the hardware and recordings, one the fitting, and one the MuJoCo arm and evaluation. Each student spends about 12–15 hours a week.

**Deliverables.** Fitted extended friction models for the STS3215; tracking error on the real and simulated SO-101 for each model; a pull request to BAM.

**Codebase and possible PRs.** [BAM](https://github.com/Rhoban/bam) · **Direct:** [BAM #13 STS3215 has only the m1 model](https://github.com/Rhoban/bam/issues/13) · **Starter:** [BAM #8 document the drive_backdrive.py script](https://github.com/Rhoban/bam/issues/8)

**Agentic version (MCP, Python)**

- Wrap recording, fitting and evaluation as tools with the [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), and let an AI agent choose which trajectory to record next.
- Result: model error against the number of trajectories used, for the agent's choice and for a fixed schedule.

**Role coverage**

- Covers: system identification on real hardware; actuator and friction modeling; MuJoCo and MJCF; Sim2Real tracking on a real arm; contributing to an open-source library.
- Gaps: no GPU simulation, no Isaac Lab and no policy training.

## Hardware and tools

Projects 3, 5 and 6 need only GPUs, and project 4 adds one servo bench. Projects that use Isaac Sim (1, 3, 5, and 2 with an Isaac Sim twin) need a gaming GPU at the [Isaac Sim minimum](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html): a GeForce RTX 4080 16 GB, with the RTX 5080 16 GB recommended. Cheaper 16 GB cards (RTX 4060 Ti 16 GB, 5060 Ti 16 GB) meet the memory figure but are below the listed GPU, and laptops are not listed, so test before relying on them; projects 4 and 6 run on any 8 GB gaming GPU (GeForce RTX), including laptops. Project 5 can share two or three GPUs across the team. Projects 1 and 2 need a lab cell that costs roughly $35,000–$45,000 in the US, so they suit universities and startups that already own an arm.

| Item | Used in | Example | Listed price |
| --- | --- | --- | --- |
| Gaming GPU: GeForce RTX 4080 16 GB or better, or a cloud L4 or A10 | 1, 2, 3, 5 | Gaming PC, lab workstation or cloud credits | [NVIDIA US](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5080/) · [NVIDIA India](https://www.nvidia.com/en-in/geforce/graphics-cards/50-series/rtx-5080/) |
| Gaming GPU: GeForce RTX with 8 GB of VRAM or more | 4, 6 | Gaming PC or laptop | [NVIDIA US](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5060-family/) · [NVIDIA India](https://www.nvidia.com/en-in/geforce/graphics-cards/50-series/rtx-5060-family/) |
| Servo and pendulum bench | 4 | ROBOTIS Dynamixel MX-64 or MX-106, and a Feetech STS3215 | Check current pricing |
| Collaborative arm | 1, 2 | Universal Robots UR3e | $33,011 at [Vention](https://vention.com/parts/universal-robots-ur3e-polyscope-5-2446); from about $23,000 according to [Standard Bots](https://standardbots.com/articles/universal-robot-price) |
| Research arm (alternative) | 1, 2 | Franka Research 3 | Quote only ([Generation Robots](https://www.generationrobots.com/en/403992-7-axis-franka-research-3-robotic-arm-fci-licence.html)) |
| Depth camera | 1, 2 | Intel RealSense D405 | $739.95 at [SparkFun](https://www.sparkfun.com/intel-realsensetm-depth-camera-d405.html); lower at other resellers |
| 6-axis force/torque sensor | 1 | ATI Mini45 | $2,499 at [Robotics Center](https://www.roboticscenter.ai/store/product/ati-mini45-ft) |
| 6-axis force/torque sensor (alternative) | 1 | Bota Systems SensONE | €5,050–€6,896 at [Unchained Robotics](https://unchainedrobotics.de/en/brands/bota-systems) |
| NIST Task Board 1 | 1, 2 | Laser-cut from NIST build files | Materials only ([NIST task boards](https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly)) |

**Where to buy gaming GPUs.** US: [RTX 5080 16 GB](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5080/) and [RTX 5060 family](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5060-family/) at NVIDIA, or [Amazon](https://www.amazon.com/s?k=rtx+5060). India: [RTX 5080 16 GB](https://www.nvidia.com/en-in/geforce/graphics-cards/50-series/rtx-5080/) and [RTX 5060 family](https://www.nvidia.com/en-in/geforce/graphics-cards/50-series/rtx-5060-family/) at NVIDIA India, [Amazon.in](https://www.amazon.in/s?k=rtx+5080) or [PrimeABGB](https://www.primeabgb.com/?s=rtx+5080&post_type=product).

**Gaming GPU or cloud GPU.** Every GPU project runs on either. Isaac Sim documents cloud deployment on AWS, Azure, Google Cloud and NVIDIA Brev ([cloud deployment](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/install_cloud.html)); suitable AWS instances are [G6 (NVIDIA L4)](https://aws.amazon.com/ec2/instance-types/g6/) and [G5 (NVIDIA A10G)](https://aws.amazon.com/ec2/instance-types/g5/).

All the software is free to download; check each license for commercial use: [Isaac Lab](https://github.com/isaac-sim/IsaacLab), [Isaac Sim](https://github.com/isaac-sim/IsaacSim), [MuJoCo](https://github.com/google-deepmind/mujoco), [MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp), [Newton](https://github.com/newton-physics/newton), [NVIDIA Warp](https://github.com/NVIDIA/warp), [cuRobo](https://github.com/NVlabs/curobo), [ros2_control](https://github.com/ros-controls/ros2_control), [MoveIt 2](https://github.com/moveit/moveit2), [cudarc](https://github.com/chelsea0x3b/cudarc), [Rust-CUDA](https://github.com/rust-gpu/rust-cuda), [rclrs](https://github.com/ros2-rust/ros2_rust).

In India, arms and force sensors are bought through local distributors and carry import duty, so expect quotes above US list prices. A team without a cell can still do projects 3, 4, 5 or 6 at full depth.

## Demand in India

- **Bengaluru:** there is clear demand. Wipro's Robotics Simulation Engineer role (posted 2026-02-25) builds simulation environments with ROS, Gazebo and NVIDIA Isaac Sim, and asks for robot modeling in URDF and SDF (robot and simulation description formats) and for CAD integration ([posting](https://careers.wipro.com/job/Bengaluru-CTO-Robotics-Simulation-Engineer-IND-560035/1326873955/)).
- **Remote from India:** Black Coffee Robotics advertised a robotics engineer role in India for "simulation-first development with ROS2, Isaac Sim, and MuJoCo" on robot arms, with remote flexibility ([listing](https://embedded.jobs/job/Robotics-Engineer-with-Black-Coffee-Robotics-3065c4), now expired).
- **Kerala:** robotics is growing, but simulation roles are rare.
  - Zoho opened a campus in Kottarakkara and acquired the Kerala startup Asimov Robotics ([The Wire](https://m.thewire.in/ptiprnews/zoho-corp-expands-rd-with-new-campus-in-kottarakkara-kerala-a-tier-four-town-and-acquires-start-up-asimov-robotics)).
  - Technopark in Thiruvananthapuram expects more than 30,000 new jobs as it expands, although these jobs are not specific to robotics ([Kerala Kaumudi](https://keralakaumudi.com/en/kerala/general/thiruvananthapurams-technopark-turns-35-30000-new-job-openings-soon-1580043)).
  - No Isaac Sim or MuJoCo postings in Kerala were found at the time of writing.
- **Also worth checking:** CynLr (Bengaluru) and Perceptyne, both hiring in robotics in late 2026 ([Landed](https://www.landed.jobs/startups/robotics)).
- **For Kerala students:** these projects lead mainly to Bengaluru, remote and international roles. A public repository with real Sim2Real numbers counts the same from anywhere.

## How hiring managers will judge your project

A finished project is evidence that you can build simulation that transfers to real robots and state how far it is from reality, which is the skill current postings ask for. Agile Robots' Sim2Real simulation engineer in Munich runs physical robot experiments, tunes model parameters and improves simulation fidelity with MuJoCo, Isaac Sim or Gazebo ([posting](https://agile-robots-se.jobs.personio.de/job/2334343)). Mobileye's Sim2Real engineer role in Shanghai names Isaac Sim with the Newton engine, or MuJoCo, and system identification against physical hardware ([posting](https://careers.mobileye.com/jobs/sim2real-engineer/859b1503-3062-4938-93db-3108e5e04d76)). Startups hire for the same skills: Drift's founding simulation engineer builds digital twins with system identification, domain randomization and sensor models in MuJoCo, Isaac Sim/Lab and ROS 2 ([posting](https://radiancefields.com/job-board/founding-robotics-simulations-engineer-drift-dc6ec157)), and Ambi Robotics, whose parcel sorting is built on Sim2Real, hires research engineers in motion planning and contact physics ([posting](https://simplify.jobs/p/59957173-6e17-4166-b2b4-57a40eafa383/Senior-Robotics-Research-Engineer)). Other US companies worth checking: Formic, Standard Bots, Vention and Sereact.

| Project | What it shows about you | Judge it by |
| --- | --- | --- |
| 1. Contact-rich insertion on a real robot | Takes the same task through two physics engines to a real robot | Real Task Board 1 score per engine |
| 2. Digital twin of a robot cell | Builds a twin of real hardware, with sensor models, from start to finish | Sim2Real gap over at least 20 trials; real NIST score |
| 3. Domain randomization study | Runs NVIDIA's Sim2Real assembly workflow and measures what matters | Held-out success per strategy, in two engines; parameter ablation |
| 4. Differentiable actuator identification | Identifies actuator models; knows when gradients are unreliable | Prediction error on a real servo against BAM and Isaac Lab; reported failure cases |
| 5. Generalist assembly policy | Research-level policy learning across many parts | Held-out assemblies compared with SRSA |
| 6. Rust and CUDA contact-analytics engine | Builds fast, safe infrastructure for robot data | Measured speedups; segmentation compared with published baselines |
| 7. Actuator models on a laptop | System identification on real hardware with no GPU | Tracking error per model; a merged BAM contribution |

- **Bring:** a public repository, a video, and the numbers above with trial counts. A result that works only in simulation is not a Sim2Real result.
- **Ask for a sponsor:** a local lab or startup that lends cell time or a force/torque sensor turns project 3, 4, 5 or 6 into a real-robot result, and puts your team in front of a hiring manager.

## For students

Choose by what you can access, not by ambition. Every project is measured against a published result or a real robot.

- **A laptop only:** project 7 in one term, with an SO-101 kit and a spare servo.
- **GPU or cloud credits only:** project 3, 4 or 6 in one term (project 4 also needs one servo bench), or project 5 over two terms. Most engineering colleges in India and the US can support this.
- **A lab with a UR or Franka arm:** project 2 in one term, or project 1 as a thesis-length project. In practice, these are research universities and institutes with manipulation labs.
- **Effort:** 12–15 hours a week per student for the 12-week projects, and 15–20 hours for the 6-month ones. Expect the first two weeks to go to setup and reproduction.
- **Roles:** each specification splits the work three ways. Keep one person on evaluation from week 1, so that the numbers are not left to the end.

A strong finish has four parts: a public repository that runs with one command, a short video, results reported with trial counts and held-out tests, and a write-up that names what did not work. Projects 1 and 5 should aim for an IROS or ICRA workshop paper.

### Footnote: adding a real robot to the GPU-only projects

Projects 3, 4, 5 and 6 are strong robotics projects in their own right. Each is measured against a published result and extends recent research. Without a physical robot, however, a hiring manager will give less weight to their Sim2Real claims: they show results in simulation or on recorded data, not that a robot succeeded. A short real-robot check at the end closes that gap.

- **Low-cost arm:** the SO-101 kit costs $271.99–$277.99 at [Seeed Studio](https://www.seeedstudio.com/SO-ARM101-Low-Cost-AI-Arm-Kit-p-6426.html) ([open design](https://github.com/TheRobotStudio/SO-ARM100), software in Hugging Face [LeRobot](https://github.com/huggingface/lerobot)). It is enough to demonstrate the pipeline on hardware, but too imprecise for credible insertion numbers.
- **Borrowed lab sessions:** ask a university manipulation lab for a few scheduled sessions on its industrial arm. For example, IIT Jodhpur's robotics lab lists a UR5 collaborative robot ([lab page](https://home.iitj.ac.in/~surilshah/roboticslab.php)). Arrive with the simulation and trial protocol ready, so that you need only a few sessions.
- **Startup or integrator partner:** automation startups and Universal Robots integrators own cells and want to meet candidates. Hirebotics, a UR integrator, has rented collaborative robots by the hour ([2018 case study](https://www.roboticstomorrow.com/article/2018/07/universal-robots-solves-production-challenges-in-creating-revolutions-assembly-line/12202); check current terms with [Hirebotics](https://www.hirebotics.com/)).

With one of these added, any of the GPU-only projects becomes a much stronger student project.

## Sources

Every link below was opened and checked on 2026-10-31 or 2026-11-09, and each arXiv ID was matched to its paper title.

**Benchmarks and data**

- [NIST robotic assembly task boards](https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly) · [Task board benchmark](https://www.nist.gov/document/benchmark-nist-assembly-task-board)
- [NIST task boards and performance measures, Frontiers 2022](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.999348/full)
- [REASSEMBLE, arXiv 2502.05086](https://arxiv.org/abs/2502.05086) · [data](https://researchdata.tuwien.ac.at/records/0ewrv-8cb44)

**Research**

- [IndustReal, arXiv 2305.17110](https://arxiv.org/abs/2305.17110) · [AutoMate, arXiv 2407.08028](https://arxiv.org/abs/2407.08028)
- [NVIDIA: bridging the Sim-to-Real gap for industrial assembly with Isaac Lab](https://developer.nvidia.com/blog/bridging-the-sim-to-real-gap-for-industrial-robotic-assembly-applications-using-nvidia-isaac-lab/)
- [BAM extended friction models for servo actuators, arXiv 2410.08650](https://arxiv.org/abs/2410.08650) · [BAM library](https://github.com/Rhoban/bam) · [Learned actuator model for ANYmal, arXiv 1901.08652](https://arxiv.org/abs/1901.08652) · [SRSA, arXiv 2503.04538](https://arxiv.org/abs/2503.04538) · [PolySim, arXiv 2510.01708](https://arxiv.org/abs/2510.01708)
- [RoboGSim, arXiv 2411.11839](https://arxiv.org/abs/2411.11839) · [Gaussian-splatting data generation for zero-shot manipulation, arXiv 2510.10637](https://arxiv.org/abs/2510.10637) · [3D Gaussian Splatting digital twin, arXiv 2601.03200](https://arxiv.org/abs/2601.03200)

**Industry context and postings**

- [Agile Robots robotics simulation engineer, Sim2Real](https://agile-robots-se.jobs.personio.de/job/2334343) · [Mobileye Sim2Real engineer, Shanghai](https://careers.mobileye.com/jobs/sim2real-engineer/859b1503-3062-4938-93db-3108e5e04d76) · [Drift founding robotics simulations engineer](https://radiancefields.com/job-board/founding-robotics-simulations-engineer-drift-dc6ec157) · [Ambi Robotics senior research engineer](https://simplify.jobs/p/59957173-6e17-4166-b2b4-57a40eafa383/Senior-Robotics-Research-Engineer)
- India: [Wipro robotics simulation engineer, Bengaluru](https://careers.wipro.com/job/Bengaluru-CTO-Robotics-Simulation-Engineer-IND-560035/1326873955/) · [Black Coffee Robotics engineer](https://embedded.jobs/job/Robotics-Engineer-with-Black-Coffee-Robotics-3065c4) · [Zoho acquires Asimov Robotics](https://m.thewire.in/ptiprnews/zoho-corp-expands-rd-with-new-campus-in-kottarakkara-kerala-a-tier-four-town-and-acquires-start-up-asimov-robotics) · [Technopark expansion](https://keralakaumudi.com/en/kerala/general/thiruvananthapurams-technopark-turns-35-30000-new-job-openings-soon-1580043)

**Tools**

- Simulation: [Isaac Lab](https://github.com/isaac-sim/IsaacLab) · [Isaac Sim](https://github.com/isaac-sim/IsaacSim) · [MuJoCo](https://github.com/google-deepmind/mujoco) · [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) · [MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp) · [Newton](https://github.com/newton-physics/newton) · [NVIDIA announcement of Newton](https://developer.nvidia.com/blog/announcing-newton-an-open-source-physics-engine-for-robotics-simulation/) · [IndustRealLib](https://github.com/NVlabs/industreallib) · [MuJoCo Menagerie SO-101](https://github.com/google-deepmind/mujoco_menagerie/tree/main/robotstudio_so101) · [LeRobot](https://github.com/huggingface/lerobot) · [BAM #13](https://github.com/Rhoban/bam/issues/13) · [Isaac Lab actuator models](https://isaac-sim.github.io/IsaacLab/main/source/api/lab/isaaclab.actuators.html) · [Newton #5220](https://github.com/newton-physics/newton/issues/5220) · [Newton #4397](https://github.com/newton-physics/newton/issues/4397) · [Newton PR #4504](https://github.com/newton-physics/newton/pull/4504) · [Isaac Lab 3.0 release](https://github.com/isaac-sim/IsaacLab/releases/tag/v3.0.0) · [Isaac Lab PhysX↔Newton transfer guide](https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/transfer_policies_between_physx_and_newton.html) · [SRSA code](https://github.com/NVlabs/SRSA) · [Newton solvers](https://newton-physics.github.io/newton/latest/solvers/index.html) · [mjlab](https://github.com/mujocolab/mjlab) · [Isaac Sim requirements](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)
- GPU programming: [NVIDIA Warp](https://github.com/NVIDIA/warp) · [cudarc](https://github.com/chelsea0x3b/cudarc) · [Rust-CUDA](https://github.com/rust-gpu/rust-cuda) · [PyO3](https://github.com/PyO3/pyo3)
- Agentic AI: [MCP Rust SDK (rmcp)](https://github.com/modelcontextprotocol/rust-sdk) · [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) · [ros-mcp-server](https://github.com/robotmcp/ros-mcp-server) · [ROSBag MCP Server, arXiv 2511.03497](https://arxiv.org/abs/2511.03497)
- Robotics stack: [ros2_control](https://github.com/ros-controls/ros2_control) · [MoveIt 2](https://github.com/moveit/moveit2) · [rclrs](https://github.com/ros2-rust/ros2_rust) · [cuRobo](https://github.com/NVlabs/curobo) · [easy_handeye2](https://github.com/marcoesposito1988/easy_handeye2) · [CoACD](https://github.com/SarahWeiii/CoACD) · [librealsense](https://github.com/IntelRealSense/librealsense) · [pycma](https://github.com/CMA-ES/pycma)

**Prices**

- [Vention UR3e](https://vention.com/parts/universal-robots-ur3e-polyscope-5-2446) · [Standard Bots UR price guide](https://standardbots.com/articles/universal-robot-price) · [Generation Robots Franka Research 3](https://www.generationrobots.com/en/403992-7-axis-franka-research-3-robotic-arm-fci-licence.html) · [SparkFun RealSense D405](https://www.sparkfun.com/intel-realsensetm-depth-camera-d405.html) · [Robotics Center ATI Mini45](https://www.roboticscenter.ai/store/product/ati-mini45-ft) · [Unchained Robotics Bota Systems](https://unchainedrobotics.de/en/brands/bota-systems)
