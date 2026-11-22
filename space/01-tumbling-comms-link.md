# Communication link performance under tumbling: link budgets for a spinning satellite and flight software that survives the drop-outs

**12 weeks · laptop.** A satellite that loses attitude control, or is spun on purpose, turns its antenna through the sky. Each ground station then sees gain, link margin and visibility change every few seconds, even during a pass the orbit alone would allow. Build a tool that propagates orbit and attitude together and evaluates the full link budget against several ground stations at every time step. It outputs visibility, C/N0, Eb/N0, margin and the share of each pass with a closed link. Then use those link timelines to test how flight software behaves when the link opens and closes. Two tracks: an open-source track in NASA's F´ flight software framework and a self-contained track that needs no upstream merge.

**Difficulty: Intermediate**

**Skills to start:** Python, vectors and rotations (quaternions), basic orbital mechanics, decibels and link budgets; C++ for Track A.

**Why it is worth solving.** Mission-analysis tools compute access from geometry, but whether a link actually closes depends on where the antenna points. Basilisk's [simpleAntenna](https://avslab.github.io/basilisk/Documentation/simulation/communication/simpleAntenna/simpleAntenna.html) and [linkBudget](https://avslab.github.io/basilisk/Documentation/simulation/communication/linkBudget/linkBudget.html) modules compute EIRP, G/T, path loss, ITU-R P.676 atmospheric loss, pointing loss and carrier-to-noise. They use a Gaussian beam with no sidelobes and assume the ground antenna points perfectly. [Ansys STK](https://www.ansys.com/products/missions/ansys-stk) is the commercial standard for this analysis. Satellite operators and ground-station networks are hiring for exactly this work: the postings below cover antennas and ground stations, ground-station systems, and on-orbit operations software. On the flight side, a tumbling satellite produces a link that drops out repeatedly. F´ flight software queues frames ([ComQueue](https://fprime.jpl.nasa.gov/latest/Svc/ComQueue/docs/sdd/)), hands them to the radio ([ComStub](https://fprime.jpl.nasa.gov/latest/Svc/ComStub/docs/sdd/)) and moves files with [CFDP](https://fprime.jpl.nasa.gov/latest/Svc/Ccsds/CfdpManager/docs/sdd/). Each of these components needs to detect and recover from lost frames.

**AI angle.** Run the problem backwards: estimate the tumble rate from how a satellite's signal fades. Operators have estimated tumbling from radio-signal characteristics combined with telemetry ([Huang et al., SmallSat 2018](https://digitalcommons.usu.edu/smallsat/2018/all2018/478)). A recurrent network with a hidden Markov model has classified spin state from optical light curves ([Balachandran and Subbarao, ESA SDC8](https://conference.sdo.esoc.esa.int/proceedings/sdc8/paper/311/SDC8-paper311.pdf)). Your tool can produce labelled received-power time series for any spin rate and axis. Train a model on them, then test it on real [SatNOGS](https://network.satnogs.org/observations/) recordings. SatNOGS users have already worked out one CubeSat's tumble rate by hand ([forum thread](https://community.libre.space/t/observation-4319939-deducing-ramsat-orientation-and-tumble-rate/8149)).

**What students learn (technical)**

- Orbit propagation from TLEs (SGP4) and from orbital elements, and ground-station visibility with elevation masks
- Rigid-body attitude kinematics: quaternions, torque-free spin and how to sample random tumbles
- Antenna gain patterns and off-boresight geometry between a body-mounted antenna and each station
- The link budget term by term: EIRP, free-space path loss, atmospheric attenuation ([ITU-R P.618](https://www.itu.int/rec/R-REC-P.618), [P.676](https://www.itu.int/rec/R-REC-P.676)), G/T, C/N0, Eb/N0 and margin
- Monte Carlo analysis: link availability as a distribution over spin rates and axes, not a single number
- Space-link protocols in flight software: CCSDS framing, virtual channels, packet sequence counts, queueing and CFDP file transfer when frames are lost
- Inverse estimation: inferring spin rate from received-power time series

**Track A: open source (F´)**

- *Work area, not a fixed issue list.* F´ is growing. Issues and pull requests not written by bots went from 448 (May–Jul 2026) to 709 (Aug–Oct), and issues alone from 144 to 297. New issues arrive at 39–139 a month. On 2026-11-21, 375 open issues had no assignee, and 362 of those were not referenced by any open pull request. 40 of the 362 are in the comms stack (CCSDS framing, ComQueue, ComStub, CFDP, file uplink and downlink). In Aug–Oct, maintainers merged 82 pull requests from 42 authors outside NASA's organization. Every contribution starts with an issue, and the Change Control Board must approve it before work starts. Do not start an issue whose status on the [CCB board](https://github.com/orgs/nasa/projects/21/views/17) is "CCB", "Backlog - Deferred" or "No Status". Maintainers may close pull requests that look AI-generated without clear author understanding ([CONTRIBUTING](https://github.com/nasa/fprime/blob/devel/CONTRIBUTING.md)). The issues below are examples: pick yours in week 1, confirm their board status, and comment before writing code.
- *Example open, unassigned issues (2026-11-21):* [#6407 ComStub reports SUCCESS after a failed send, so the lost frame goes unnoticed](https://github.com/nasa/fprime/issues/6407) · [#6406 add enable/disable to ComQueue](https://github.com/nasa/fprime/issues/6406) · [#6376 a cancelled CFDP Class 2 receive sends no Finished PDU](https://github.com/nasa/fprime/issues/6376) · [#6256 CCSDS stack with multiple virtual channel IDs](https://github.com/nasa/fprime/issues/6256) · [#6134 ApidManager shares one sequence count per APID across uplink and downlink](https://github.com/nasa/fprime/issues/6134)
- *Work:* build the F´ reference application and its [ground system](https://github.com/nasa/fprime-gds) ([tutorials](https://fprime.jpl.nasa.gov/latest/docs/tutorials/)). Put a link emulator between them that drops frames whenever the Track B tool says the margin is below zero. Use it to reproduce two or three issues with unit tests that fail before the fix. Fix them, and measure frames lost, files completed and recovery time on tumbling-link timelines before and after.
- *Deliverables:* merged fixes with tests; the link emulator; before-and-after measurements on recorded tumbling timelines.

**Track B: self-contained**

- Propagate the orbit with [Skyfield](https://rhodesmill.org/skyfield/) and [sgp4](https://pypi.org/project/sgp4/) from [CelesTrak](https://celestrak.org/NORAD/elements/) data, or with [Orekit](https://www.orekit.org/). Compute visibility for at least three ground stations.
- Propagate attitude for fixed spins about each body axis and for random tumbles. Use [Basilisk](https://github.com/AVSLab/basilisk) or your own quaternion integrator, and compute the antenna boresight relative to each station.
- Build the link budget from a gain pattern, path loss, [ITU-Rpy](https://github.com/inigodelportillo/ITU-Rpy) atmospheric loss and station G/T. Output C/N0, Eb/N0 and margin at each step, plus visibility and link-closed timelines.
- Run Monte Carlo cases over spin rates and axes. Report the percentage of each pass with a closed link, and how it changes with antenna type, frequency band and orbit.
- Train the spin-rate estimator described under the AI angle on simulated passes, and test it on SatNOGS recordings of a satellite known to tumble.
- *Deliverables:* an open-source tool with tests; timelines and margin plots; a validation report; the estimator's error on simulated and real passes.

**Timeline**

1. Weeks 1–2: propagate the orbit and compute visibility for several stations, and check pass times against GMAT. In Track A, build the F´ reference app and claim issues.
2. Weeks 3–4: propagate attitude for fixed spins and random tumbling, and compute the boresight angle to each station. In Track A, reproduce the chosen issues with tests.
3. Weeks 5–6: build the link budget and compute C/N0, Eb/N0 and margin at each step.
4. Weeks 7–8: produce visibility and link-closed timelines. Track A connects them to the link emulator and fixes the issues.
5. Weeks 9–10: run Monte Carlo cases over spin rates and axes. Train and test the spin-rate estimator.
6. Weeks 11–12: generalize to other orbits, antennas and bands; measure, and write up.

**Industry benchmark.** Check pass start and end times against [NASA GMAT](https://github.com/nasa/GMAT), the free mission-analysis tool. Check atmospheric terms against [ITU-Rpy](https://github.com/inigodelportillo/ITU-Rpy), which is [validated](https://itu-rpy.readthedocs.io/en/latest/validation.html) against ITU's own test cases for P.618 and P.676. Check the full link budget against Basilisk's linkBudget module for the same geometry. For real-world agreement, compare predicted fading against [SatNOGS](https://network.satnogs.org/observations/) observations, which publish each pass's recording. Report link availability as a distribution across Monte Carlo cases, not one value.

**Team.** One student owns orbit and visibility, one attitude, antenna geometry and the link budget, and one the analysis plus either the F´ work or the estimator. About 12–15 hours a week each.

**Who's hiring**

- *US:* [AST SpaceMobile](https://ast-science.com/company/careers/?gh_jid=4753276005), [Astranis](https://job-boards.greenhouse.io/astranis/jobs/4711347006), [SpaceX](https://job-boards.greenhouse.io/spacex/jobs/8706537002)
- *India:* [AST SpaceMobile](https://ast-science.com/company/careers/?gh_jid=4718596005)
- *Indian startups in this area:* [Dhruva Space](https://www.dhruvaspace.com/press-releases/dhruva-space-becomes-first-recipient-of-investment-under-india-sovereign-space-tech-fund-the-antariksh-venture-capital-fund)
- *Job listings, November 2026:* satellite: US 3,295, India 13,219 (US from Dice, India from Naukri)
- *Hiring trend, past year:* US: satellites and aerospace 1.8% → 2.4% and embedded 2.8% → 3.3% of Hacker News "Who is hiring" posts. India: AI/ML postings +32%, GCC postings +18% ([Naukri JobSpeak, Oct 2026](https://www.staffingindustry.com/news/global-daily-news/indias-white-collar-hiring-jumps-14-in-october-auto-sector-leads)).

**Job fit.** Medium-high for link-budget, mission-analysis, ground-segment and flight-software roles. Barrier: medium (orbital mechanics, RF basics, C++ for Track A).
