---
type: Phenomenon
title: robot singularity
description: Robot configurations in which joint motion is ill-conditioned, which must be checked in simulation before running a robot tool path.
tags: []
sources:
- id: R0267
  resource: /references/R0267.md
  title: Robot-based incremental sheet forming - the tool path planning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Robot configurations in which joint motion is ill-conditioned, which must be checked in simulation before running a robot tool path.

# Key facts

- Singularity problems and robot joint limits must be checked in simulation before the robot program is generated, to avoid collisions and failed motions.[^R0267]

# Related concepts

- [roboforming](/tooling_equipment/roboforming.md)
- [robot joint limit](/process_design_simulation/robot-joint-limit.md)
- [offline robot programming simulation](/process_design_simulation/offline-robot-programming-simulation.md)

[^R0267]: Robot-based incremental sheet forming - the tool path planning (2021), p. 1, 6, 7
