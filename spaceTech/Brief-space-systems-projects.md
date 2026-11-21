# Spacecraft systems projects

As of 2026-10-31

Each issue link is labeled **Direct** (part of the project work), **Related** (the same code or tool the project uses) or **Starter** (a first contribution to that codebase).

Projects 1 and 2 are HEX20 Labs problem statements, used as HEX20 wrote them. Projects 3–6 are new.

### 1. Communication link performance under tumbling (from HEX20)

- This project builds a tool that predicts whether a tumbling or spinning satellite can still communicate with several ground stations, by combining its orbit, its rotation and its antenna gain pattern at every time step.
- It produces a timeline for each station showing visibility and when the link closes, with link margin, C/N0 and Eb/N0, for any orbit, antenna, frequency band, and random or controlled rotation.
- **Difficulty:** Intermediate; **skills to start:** Python, orbital mechanics basics, rotations and quaternions, RF link budgets
- **Hardware:**
  - A laptop
- **Result:**
  - The percentage of each pass with a closed link, under random tumbling and controlled spins
- **Industry benchmark:**
  - Visibility windows and link margins cross-checked against [NASA GMAT](https://github.com/nasa/GMAT), with [Ansys STK](https://www.ansys.com/products/missions/ansys-stk) as the commercial reference
- **Codebase and possible PRs:**
  - A new open-source tool built on [Orekit](https://gitlab.orekit.org/orekit/orekit) and [ITU-Rpy](https://github.com/inigodelportillo/ITU-Rpy)
  - **Related:** [ITU-Rpy #115 refractivity temperature bug](https://github.com/inigodelportillo/ITU-Rpy/issues/115)
  - **Related:** [ITU-Rpy #109 missing P.618-14 update](https://github.com/inigodelportillo/ITU-Rpy/issues/109)

### 2. Multi-payload power scheduling (from HEX20)

- This project builds a scheduler that decides when, for how long and in what order each payload runs, per orbit, per day and per week, so that mission data return is as high as possible.
- Every schedule respects power balance, battery state-of-charge limits, peak power, minimum run times, duty cycles and spacecraft modes, at beginning and end of life, and is replayed in [Basilisk](https://github.com/AVSLab/basilisk) to confirm it.
- **Difficulty:** Intermediate; **skills to start:** Python, linear and integer optimization (MILP or CP), spacecraft power basics
- **Hardware:**
  - A laptop
- **Result:**
  - More payload operating time or data volume than a static rule-based schedule, with zero constraint violations at beginning and end of life
- **Industry benchmark:**
  - The optimal schedule from a mixed-integer or constraint-programming solver ([OR-Tools CP-SAT](https://developers.google.com/optimization/cp/cp_solver), [HiGHS](https://highs.dev/)), the baseline used in research on learned satellite schedulers ([Herrmann and Schaub, 2024](https://hanspeterschaub.info/PapersPrivate/Herrmann2024.pdf))
- **Codebase and possible PRs:**
  - [Basilisk](https://github.com/AVSLab/basilisk), [bsk_rl](https://github.com/AVSLab/bsk_rl)
  - **Related:** [Basilisk #1602 extend the instrument controller](https://github.com/AVSLab/basilisk/issues/1602)
  - **Related:** [bsk_rl #358 use Basilisk's instrument controller](https://github.com/AVSLab/bsk_rl/issues/358)

### 3. Conjunction assessment and collision-avoidance planning

- This project builds a pipeline that screens a group of satellites for close approaches, estimates the probability of collision, and plans the smallest maneuver that makes each dangerous approach safe.
- A machine-learning model predicts how the collision risk will change as new tracking data arrives, as SpaceX's Starlink team does in its automated collision avoidance ([posting](https://boards.greenhouse.io/spacex/jobs/8923946002)).
- **Difficulty:** Advanced; **skills to start:** Python or Java (Orekit), orbital mechanics, probability and covariance
- **Hardware:**
  - A laptop
- **Result:**
  - Risk-prediction accuracy compared with using the latest reported risk, and false-alarm and missed-event rates for the maneuver planner
- **Industry benchmark:**
  - ESA's [Collision Avoidance Challenge](https://kelvins.esa.int/collision-avoidance-challenge/) dataset of real conjunction data messages ([arXiv 2008.03069](https://arxiv.org/abs/2008.03069))
- **Codebase and possible PRs:**
  - A new open-source pipeline built on [Orekit](https://gitlab.orekit.org/orekit/orekit)
  - **Starter:** [open Orekit issues](https://gitlab.orekit.org/orekit/orekit/-/issues)

### 4. Telemetry anomaly detection for satellite operations

- This project builds a detector that flags faults in satellite health data (telemetry) and explains which channels caused each alert, so that operators do not have to watch every channel by hand.
- In the agentic version, an AI agent drafts a triage note for each alert through Model Context Protocol (MCP) tools, as SpaceX's on-orbit operations engineers automate fault detection ([posting](https://boards.greenhouse.io/spacex/jobs/8706537002)).
- **Difficulty:** Beginner to intermediate; **skills to start:** Python, pandas, PyTorch, time-series ML basics
- **Hardware:**
  - A laptop
- **Result:**
  - Detection scores on real ESA mission telemetry compared with the published baselines, and operator feedback on the explanations
- **Industry benchmark:**
  - The [ESA Anomaly Detection Benchmark](https://github.com/kplabs-pl/ESA-ADB) ([arXiv 2406.17826](https://arxiv.org/abs/2406.17826)), with NASA JPL's [Telemanom](https://github.com/khundman/telemanom) as a baseline
- **Codebase and possible PRs:**
  - [ESA-ADB](https://github.com/kplabs-pl/ESA-ADB), [Telemanom](https://github.com/khundman/telemanom)
  - **Direct:** [ESA-ADB #36 iForest baseline cannot run](https://github.com/kplabs-pl/ESA-ADB/issues/36)
  - **Starter:** [Telemanom #89 plotting error](https://github.com/khundman/telemanom/issues/89)

### 5. Onboard AI for Earth observation on edge hardware

- This project trains a cloud-detection model, shrinks it, and runs it on a small embedded computer of the kind carried on satellites, so that cloudy images are discarded before they use downlink time.
- It measures accuracy, latency and energy per image. HEX20's satellite buses support neural networks on board ([satsearch](https://satsearch.co/suppliers/hex20)).
- **Difficulty:** Intermediate; **skills to start:** Python, PyTorch and CNNs, C++ or Rust, Linux, quantization basics
- **Hardware:**
  - An [NVIDIA Jetson Orin Nano](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/nano-super-developer-kit/) developer kit
- **Result:**
  - Cloud-detection accuracy, latency and energy per image, and the downlink saved on a sample orbit
- **Industry benchmark:**
  - [CloudSEN12](https://cloudsen12.github.io/), an expert-labeled cloud dataset for Sentinel-2 imagery
- **Codebase and possible PRs:**
  - A new open-source onboard pipeline
  - No upstream project is targeted

### 6. Attitude determination with sensor fusion

- This project estimates a small satellite's attitude by fusing coarse and fine sun sensors, a magnetometer, a gyro, GNSS and optionally a star tracker in a multiplicative extended Kalman filter, the standard method ([Markley and Crassidis](https://link.springer.com/book/10.1007/978-1-4939-0802-8)).
- It measures accuracy for each sensor set, in sunlight and eclipse. Optional extension: B-dot detumbling with magnetorquers.
- **Difficulty:** Intermediate; **skills to start:** Python, linear algebra, rotations and quaternions, Kalman filter basics
- **Hardware:**
  - A laptop
- **Result:**
  - Attitude error per sensor set across Monte Carlo runs, in sunlight and eclipse
- **Industry benchmark:**
  - [Basilisk](https://github.com/AVSLab/basilisk)'s sensor models and its inertial UKF as the reference filter
- **Codebase and possible PRs:**
  - [Basilisk](https://github.com/AVSLab/basilisk)
  - **Direct:** a fine sun sensor or GNSS receiver model, which Basilisk lacks
