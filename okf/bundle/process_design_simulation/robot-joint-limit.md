---
type: Property
title: robot joint limit
description: Maximum travel of robot joints that constrains reachable tool paths and must be verified in simulation.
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

Maximum travel of robot joints that constrains reachable tool paths and must be verified in simulation.

# Key facts

- Joint limits of the robot are checked together with singularities in the simulation to confirm that the imposed tool path is feasible.[^R0267]

# Related concepts

- [robot singularity](/process_design_simulation/robot-singularity.md)
- [roboforming](/tooling_equipment/roboforming.md)

[^R0267]: Robot-based incremental sheet forming - the tool path planning (2021), p. 1, 6
