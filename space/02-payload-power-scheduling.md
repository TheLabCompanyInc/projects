# Multi-payload power scheduling: optimal and learned schedules under battery and solar limits

**12 weeks · laptop.** A small satellite carries several payloads, but its solar panels and battery cannot run them all at once. The schedule must decide when, for how long and in what order each payload runs, per orbit, per day and per week. Battery charge must stay inside its safe band through eclipses and peak loads, and the schedule must stay feasible at end of life, when panels and battery have degraded. Fixed rule-based schedules either leave energy unused or risk breaking these limits. Model generation, storage and loads in simulation, and formulate the schedule as a mixed-integer or constraint program. Then compare the optimum with a static baseline and with a learned scheduler. Two tracks: an open-source track in Basilisk and its reinforcement-learning companion bsk_rl, and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, linear and integer optimization (MILP or constraint programming), basic spacecraft power (solar arrays, batteries, eclipse), basic probability.

**Why it is worth solving.** Operators of satellite constellations treat power-limited scheduling as a dedicated engineering job. SpaceX hires software engineers for Starlink power optimization, Muon Space hires flight-dynamics engineers for its mission-planning platform, and AST SpaceMobile hires spacecraft power-systems engineers (postings below). NASA JPL's [ASPEN](https://superintelligence.jpl.nasa.gov/public/projects/aspen/) planning framework has supported scheduling for spacecraft, rovers and ground antennas. Open simulators now model the power system directly. Basilisk has [solar-panel, battery and power-sink modules](https://github.com/AVSLab/basilisk/tree/develop/src/simulation/power) with a [power demo](https://avslab.github.io/basilisk/examples/scenarioPowerDemo.html). Its companion [bsk_rl](https://github.com/AVSLab/bsk_rl) wraps Basilisk spacecraft, including battery and data-storage limits, as reinforcement-learning environments for tasking. The hard parts are constraints that couple across time: minimum on-times, cooldowns and battery state of charge. Schedules also have to hold at end of life, and they have to be checked in simulation, not only in the model.

**AI angle.** Reinforcement learning is now an active alternative to optimization for satellite tasking under resource constraints. One study trains a single-satellite policy in bsk_rl and deploys it on every satellite of a constellation, maximizing collected and downlinked targets without violating onboard resource limits ([Herrmann, Stephenson and Schaub](https://hanspeterschaub.info/PapersPrivate/Herrmann2024.pdf)). Another compares five RL algorithms, with battery modelling, against a genetic algorithm ([Herrmann and Schaub, 2023](https://www.frontiersin.org/journals/space-technologies/articles/10.3389/frspt.2023.1263489/full)). This project can train a policy in bsk_rl and measure it against your own provable optimum. For a learned power model, ESA's [Mars Express Power Challenge](https://kelvins.esa.int/mars-express-power-challenge/) released three Martian years of telemetry for predicting a subsystem's power draw.

**What students learn (technical)**

- Power-system modelling: solar generation against sun incidence and eclipse, battery state-of-charge dynamics, charge and discharge efficiency, and beginning- versus end-of-life degradation
- Mixed-integer and constraint formulations: time-indexed binary activation variables, big-M constraints, minimum on-time and off-time, duty-cycle and mode-compatibility constraints
- Horizon management: orbit, day and week horizons, and rolling-horizon re-planning when a long horizon is too slow to solve
- Robust scheduling: feasibility under worst-case generation rather than nominal conditions
- Simulation-in-the-loop validation: replaying a schedule in a physics simulation and catching violations the model missed
- Reinforcement learning for scheduling: Markov decision process design, rewards, PPO training, and how to compare a policy with an optimum fairly
- Measuring optimality gap, solve time and utility gain over a baseline

**Track A: open source (Basilisk and bsk_rl)**

- *Work area, not a fixed issue list.* Basilisk is growing. Issues and pull requests not written by bots went from 115 (May–Jul 2026) to 158 (Aug–Oct), and issues alone from 32 to 51. bsk_rl went from 12 to 18. New Basilisk issues arrived at 6–31 a month in May–Oct and 40 in November 1–21. On 2026-11-21, 23 open issues across the two repositories (7 in Basilisk, 16 in bsk_rl) had no assignee and were not referenced by any open pull request. Basilisk issues often get a pull request within days, so claim early and watch for new ones. In Aug–Oct, Basilisk merged 105 pull requests from 17 authors, 16 of them other than the lab director, and bsk_rl merged 5 from 4 authors. Basilisk pull requests go to `develop`, are rebased onto it and need at least one approving review; AI-assisted code is allowed, but the human author is responsible for it ([Basilisk CONTRIBUTING](https://github.com/AVSLab/basilisk/blob/develop/CONTRIBUTING.md)). bsk_rl changes are proposed through an issue template first. Commits read `[#XXX] message`, the code passes Black, Ruff and isort, and every change has unit and integration tests ([bsk_rl CONTRIBUTING](https://github.com/AVSLab/bsk_rl/blob/develop/CONTRIBUTING.md)). The issues below are examples: pick and claim yours in week 1.
- *Example open, unassigned issues (2026-11-21):* [#233 a target is imaged during a charging action](https://github.com/AVSLab/bsk_rl/issues/233) · [#358 replace the space-imaging acquisition gate with Basilisk's simpleInstrumentController](https://github.com/AVSLab/bsk_rl/issues/358) · [#236 pass new and total data to `calculate_reward`](https://github.com/AVSLab/bsk_rl/issues/236) · [#288 other satellites retask after one satellite dies](https://github.com/AVSLab/bsk_rl/issues/288) · [#141 handle targets that appear and disappear over time](https://github.com/AVSLab/bsk_rl/issues/141)
- *Work:* take two or three issues to merged pull requests. #233 is a power-scheduling bug in its own right: an instrument command left on while the satellite switches to charging. Reproduce each issue with a failing test, then fix it. Measure the effect on a bsk_rl environment with battery limits, counting violations and reward before and after.
- *Deliverables:* merged fixes with tests; before-and-after measurements.

**Track B: self-contained**

- Model generation, eclipse and loads for one orbit in Basilisk, starting from the [power demo](https://avslab.github.io/basilisk/examples/scenarioPowerDemo.html). Use end-of-life degradation factors for the panels and battery.
- Write a static, rule-based schedule as the baseline.
- Formulate the schedule as a mixed-integer or constraint program in [Pyomo](https://www.pyomo.org/), with [OR-Tools CP-SAT](https://developers.google.com/optimization/cp/cp_solver) or [HiGHS](https://highs.dev/) ([Gurobi](https://www.gurobi.com/academia/academic-program-and-licenses/) is free for academic use). Include the following constraints:
  - power balance
  - state-of-charge band
  - peak power
  - minimum operation time
  - duty cycle and cooldown
  - mode compatibility
  - payload priority
- Solve over orbit, day and week horizons at beginning and end of life. Use a rolling horizon where the week is too slow.
- Replay every schedule in Basilisk and confirm that no constraint is violated.
- Train a PPO policy in bsk_rl on the same spacecraft and compare it with the optimum.
- *Deliverables:* an open-source scheduler with tests; schedules for each horizon at beginning and end of life; a comparison of the baseline, the optimum and the learned policy.

**Timeline**

1. Weeks 1–2: reproduce the Basilisk power demo and model one orbit. In Track A, install bsk_rl, run an example environment and claim issues.
2. Weeks 3–4: write the rule-based baseline. In Track A, reproduce the chosen issues with tests.
3. Weeks 5–7: formulate and solve the optimization model. In Track A, fix the issues.
4. Weeks 8–9: solve every horizon at beginning and end of life, and train the bsk_rl policy.
5. Week 10: replay all schedules in Basilisk and check for violations.
6. Weeks 11–12: measure, and write up.

**Industry benchmark.** For each horizon, report the solver's optimality gap and solve time. HiGHS, CP-SAT and Gurobi each report a proven bound, so the gap against the optimum is exact. Report utility gain over the static baseline, and require zero violations in Basilisk replay at end of life. For the learned scheduler, use the environments and PPO setup in bsk_rl's [benchmark suite](https://github.com/AVSLab/bsk_rl/tree/develop/benchmarks), the same tooling as the published RL studies above. Report results per horizon and at both beginning and end of life.

**Team.** One student owns the power model and Basilisk replay, one the optimization model, and one the baseline, the learned scheduler and evaluation (plus the Track A fixes). About 12–15 hours a week each.

**Who's hiring**

- *US:* [SpaceX](https://job-boards.greenhouse.io/spacex/jobs/8647459002), [Muon Space](https://job-boards.greenhouse.io/muonspace/jobs/5150891007), [AST SpaceMobile](https://ast-science.com/company/careers/?gh_jid=4738656005)
- *India:* [AST SpaceMobile](https://ast-science.com/company/careers/?gh_jid=4728143005)
- *Indian startups in this area:* [Pixxel](https://siliconangle.com/2026/09/07/hyperspectral-satellite-startup-pixxel-nabs-100m-investment/), [Dhruva Space](https://www.dhruvaspace.com/press-releases/dhruva-space-becomes-first-recipient-of-investment-under-india-sovereign-space-tech-fund-the-antariksh-venture-capital-fund)
- *Job listings, November 2026:* satellite: US 3,295, India 13,219 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: satellites and aerospace 1.8% → 2.4% and simulation 1.3% → 1.7% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** High for mission-planning, power-systems and operations-software roles. Barrier: medium (optimization modelling; reinforcement learning for the stretch).
