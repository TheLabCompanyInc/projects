# Sim2Real assembly projects

As of 2026-11-09

All GPUs here are consumer gaming GPUs (NVIDIA GeForce RTX) or cloud GPUs ([Isaac Sim cloud deployment](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/install_cloud.html); AWS [G6, L4](https://aws.amazon.com/ec2/instance-types/g6/) or [G5, A10G](https://aws.amazon.com/ec2/instance-types/g5/)). **Where to buy gaming GPUs.** US: [RTX 5080 16 GB](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5080/) and [RTX 5060 family](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5060-family/) at NVIDIA, or [Amazon](https://www.amazon.com/s?k=rtx+5060). India: [RTX 5080 16 GB](https://www.nvidia.com/en-in/geforce/graphics-cards/50-series/rtx-5080/) and [RTX 5060 family](https://www.nvidia.com/en-in/geforce/graphics-cards/50-series/rtx-5060-family/) at NVIDIA India, [Amazon.in](https://www.amazon.in/s?k=rtx+5080) or [PrimeABGB](https://www.primeabgb.com/?s=rtx+5080&post_type=product).

Each issue link is labeled **Direct** (part of the project work), **Related** (the same code or tool the project uses) or **Starter** (a first contribution to that codebase).

### 1. Contact-rich insertion on a real robot

- This project trains peg, gear and nut-and-bolt insertion in simulation and transfers it to a real robot arm with a force/torque sensor. It starts from Isaac Lab's force-aware peg, gear and nut tasks on a Franka arm, adds a [Newton](https://github.com/newton-physics/newton) preset to them, and compares how well PhysX- and Newton-trained policies transfer, using Isaac Lab's [PhysX↔Newton transfer matrix](https://isaac-sim.github.io/IsaacLab/v3.0.0/source/how-to/transfer_policies_between_physx_and_newton.html).
- In the agentic version, a Rust safety layer protects the hardware and an AI agent runs evaluation trials through [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol/rust-sdk) tools, with human approval before each motion.
- **Difficulty:** Advanced; **skills to start:** Python, PyTorch, reinforcement learning basics, ROS 2 and Linux
- **Hardware:**
  - A robot arm, a force/torque sensor and a workstation with a gaming GPU (GeForce RTX 4080 16 GB or better) (the [Isaac Sim minimum](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html))
- **Result:**
  - The real Task Board 1 score for policies trained in each simulator, and success, accuracy and cycle time in simulation and on the robot
- **Industry benchmark:**
  - [NIST Task Board 1](https://www.nist.gov/document/benchmark-nist-assembly-task-board), run on a real robot
- **Codebase and possible PRs:**
  - [Newton](https://github.com/newton-physics/newton)
  - **Related:** [#4756 nearly coincident capsule-box contacts](https://github.com/newton-physics/newton/issues/4756)

### 2. Digital twin of a robot cell

- This project builds a simulated copy (digital twin) of a real arm, gripper, camera and task board from CAD models and scans, described in URDF, MJCF and USD, and drives both the twin and the robot from one ROS 2 stack, with motion planning by [cuRobo](https://github.com/NVlabs/curobo).
- It fits camera and depth noise models to real sensor data and measures the image error on held-out views, with a Gaussian-splatting visual twin ([RoboGSim](https://arxiv.org/abs/2411.11839)) as a stretch goal. In the agentic version, a Rust ROS 2 watchdog enforces safety limits and an AI agent runs the trials through limited MCP tools.
- **Difficulty:** Intermediate; **skills to start:** Python, ROS 2, Linux and camera geometry; C++ or CUDA helps
- **Hardware:**
  - A robot arm, a depth camera and a gaming GPU (GeForce RTX 4080 16 GB or better for an Isaac Sim twin, 8 GB for a MuJoCo twin)
- **Result:**
  - Success, accuracy and cycle time in simulation and on the robot, over at least 20 trials per condition, and the error between simulated and real sensor images
- **Industry benchmark:**
  - NIST Task Board 1, scored in simulation and on the robot
- **Codebase and possible PRs:**
  - [cuRobo](https://github.com/NVlabs/curobo), [ros-mcp-server](https://github.com/robotmcp/ros-mcp-server)
  - **Starter:** [cuRobo #735 URDF continuous joint fails to load](https://github.com/NVlabs/curobo/issues/735)
  - **Starter:** [ros-mcp-server #397 concurrent action goals mix results](https://github.com/robotmcp/ros-mcp-server/issues/397)
  - **Starter:** [ros-mcp-server #395 failures reported as success](https://github.com/robotmcp/ros-mcp-server/issues/395)

### 3. Domain randomization study

- This project trains an Isaac Lab insertion policy and compares randomization strategies (fixed ranges, wider ranges, and a curriculum) over physics, sensor noise, obstruction and alignment; visual randomization is a stretch goal. It builds on NVIDIA's [IndustReal](https://arxiv.org/abs/2305.17110) method.
- In the agentic version, an AI agent proposes randomization changes through [MCP](https://github.com/modelcontextprotocol/python-sdk) tools.
- **Difficulty:** Intermediate; **skills to start:** Python, PyTorch and reinforcement learning basics (PPO)
- **Hardware:**
  - A gaming GPU (GeForce RTX 4080 16 GB or better), or cloud time
  - One borrowed real-arm session
- **Result:**
  - Success on held-out conditions for each randomization strategy, across the PhysX↔Newton matrix and in one borrowed real-arm session
- **Industry benchmark:**
  - NIST Task Board 1 in simulation, with a published Isaac Lab assembly baseline reproduced first, and cross-engine testing as in [PolySim](https://arxiv.org/abs/2510.01708)
- **Codebase and possible PRs:**
  - [Isaac Lab](https://github.com/isaac-sim/IsaacLab)
  - **Related:** [#8874 FORGE policy loses linear velocity](https://github.com/isaac-sim/IsaacLab/issues/8874)
  - **Related:** [#8850 Factory peg-insertion hole diameter](https://github.com/isaac-sim/IsaacLab/issues/8850)

### 4. Differentiable actuator identification

- This project identifies servo actuator models (friction, damping and controller gains) from joint trajectories, using gradients from [Newton](https://github.com/newton-physics/newton)'s differentiable solvers, built on [NVIDIA Warp](https://github.com/NVIDIA/warp), and compares the result with black-box search (CMA-ES). Trajectories are recorded on a real servo pendulum bench, as in [BAM](https://github.com/Rhoban/bam).
- In the agentic version, an AI agent chooses which trajectories to record next through MCP fit and evaluate tools.
- **Difficulty:** Advanced; **skills to start:** Python, numerical optimization and rigid-body dynamics basics
- **Hardware:**
  - An 8 GB gaming GPU (GeForce RTX), including laptops
  - A Dynamixel MX-64 or MX-106 servo on a pendulum bench, and a Feetech STS3215 tested on a low-cost SO-101 arm
- **Result:**
  - Torque and trajectory prediction error on held-out trajectories, the cost of gradient-based and black-box fitting, and the cases where gradients fail
- **Industry benchmark:**
  - BAM's identified servo models ([arXiv 2410.08650](https://arxiv.org/abs/2410.08650)) and [Isaac Lab's built-in actuator models](https://isaac-sim.github.io/IsaacLab/main/source/api/lab/isaaclab.actuators.html)
- **Codebase and possible PRs:**
  - [Newton](https://github.com/newton-physics/newton), [BAM](https://github.com/Rhoban/bam)
  - **Direct:** [Newton #5220 BAM friction models for actuators](https://github.com/newton-physics/newton/issues/5220)
  - **Related:** [Newton #4397 modular BAM actuators, friction and backlash](https://github.com/newton-physics/newton/issues/4397)
  - **Related:** [Newton PR #4504 BAM drive and backlash support](https://github.com/newton-physics/newton/pull/4504)

### 5. Generalist assembly policy

- This project trains specialist policies on [AutoMate](https://arxiv.org/abs/2407.08028)'s 100 assemblies in Isaac Lab, distills them into one generalist, and measures success on assemblies it never trained on.
- In the agentic version, an AI agent manages the queue of specialist and generalist training runs through MCP tools.
- **Difficulty:** Advanced; **skills to start:** Python, PyTorch, reinforcement and imitation learning, multi-GPU training
- **Hardware:**
  - Two or three gaming GPUs (GeForce RTX 4080 16 GB or better), or cloud time
- **Result:**
  - The generalist's success on training and held-out assemblies, compared with specialists
- **Industry benchmark:**
  - [SRSA](https://arxiv.org/abs/2503.04538)'s held-out-assembly results, from its [released code](https://github.com/NVlabs/SRSA), zero-shot and with the same fine-tuning budget, and AutoMate's 84.5% real generalist success as the reference
- **Codebase and possible PRs:**
  - [Isaac Lab](https://github.com/isaac-sim/IsaacLab)
  - **Related:** [Isaac Lab #8874 FORGE policy loses linear velocity](https://github.com/isaac-sim/IsaacLab/issues/8874)

### 6. Rust and CUDA contact-analytics engine

- This project builds a GPU library in Rust, using [cudarc](https://github.com/chelsea0x3b/cudarc) to run CUDA kernels, that segments manipulation logs (joint states, forces, video) into labeled actions (pick, insert, remove, place). It provides a ROS 2 node and [MCP](https://github.com/modelcontextprotocol/rust-sdk) tools for AI agents.
- Safe Rust prevents buffer overruns and use-after-free errors in the host code; the CUDA kernels are not covered by these checks.
- **Difficulty:** Advanced; **skills to start:** Rust or C++, CUDA basics and Python
- **Hardware:**
  - An 8 GB gaming GPU (GeForce RTX), including laptops
- **Result:**
  - The speedup over Python, the accuracy of action segmentation, and the agent's accuracy in triaging failed runs
- **Industry benchmark:**
  - [REASSEMBLE](https://arxiv.org/abs/2502.05086)'s action labels (4,035 successful and 516 failed demonstrations) and its published baselines (DiffAct 61.5% segmentation accuracy, ConditionNET 96% failure detection)
- **Codebase and possible PRs:**
  - [cudarc](https://github.com/chelsea0x3b/cudarc), [ros-mcp-server](https://github.com/robotmcp/ros-mcp-server)
  - **Starter:** [cudarc #586 occupancy API accepts wrong parameters](https://github.com/chelsea0x3b/cudarc/issues/586)
  - **Starter:** [cudarc #603 wrong cuBLAS picked at load time](https://github.com/chelsea0x3b/cudarc/issues/603)
  - **Starter:** [ros-mcp-server #403 mock rosbridge server for tests](https://github.com/robotmcp/ros-mcp-server/issues/403)

### 7. Actuator models on a laptop (no GPU)

- This project identifies extended friction models for the Feetech STS3215 servo with [BAM](https://github.com/Rhoban/bam)'s fitting pipeline, uses them in MuJoCo on the CPU, and checks that a simulated SO-101 arm tracks the real arm better than with MuJoCo's default friction.
- In the agentic version, an AI agent chooses which trajectory to record next through MCP tools.
- **Difficulty:** Beginner to intermediate; **skills to start:** Python, basic mechanics (torque, friction) and servo wiring
- **Hardware:**
  - Any laptop; no GPU
  - An [SO-101](https://github.com/TheRobotStudio/SO-ARM100) arm kit and a spare STS3215 on a pendulum bench
- **Result:**
  - Tracking error on the real and simulated arm for MuJoCo's default friction, BAM's published model and the fitted models
- **Industry benchmark:**
  - BAM's published STS3215 model ([arXiv 2410.08650](https://arxiv.org/abs/2410.08650))
- **Codebase and possible PRs:**
  - [BAM](https://github.com/Rhoban/bam), [MuJoCo](https://github.com/google-deepmind/mujoco), [LeRobot](https://github.com/huggingface/lerobot)
  - **Direct:** [BAM #13 STS3215 has only the m1 model](https://github.com/Rhoban/bam/issues/13)
  - **Starter:** [BAM #8 document the drive_backdrive.py script](https://github.com/Rhoban/bam/issues/8)
