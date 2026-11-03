---
type: Operation
title: offline robot programming simulation
description: Designing, simulating and generating robot programs from CAD in a virtual cell before running the physical robot, here using DELMIA with CATIA.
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

Designing, simulating and generating robot programs from CAD in a virtual cell before running the physical robot, here using DELMIA with CATIA.

# Key facts

- In the reported workflow, components are designed in CATIA V5, the robot model is imported into DELMIA, the tool is mounted with a Set Tool function, and waypoints are generated automatically on the path.[^R0267]
- Because the punch orientation is fixed by default, a secondary path with user-set tag orientations, followed by interpolation, is needed to vary the tool angle.[^R0267]
- After collision-free simulation, a Create Program function generates robot program files that are uploaded to the KUKA controllers.[^R0267]

# Related concepts

- [tool path](/process_design_simulation/tool-path.md)
- [robot singularity](/process_design_simulation/robot-singularity.md)
- [robot joint limit](/process_design_simulation/robot-joint-limit.md)
- [collision checking](/process_design_simulation/collision-checking.md)

[^R0267]: Robot-based incremental sheet forming - the tool path planning (2021), p. 5, 6, 7
