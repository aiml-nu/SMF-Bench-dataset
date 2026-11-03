---
type: Test Method
title: sigma analysis
description: Statistical evaluation of stochastic simulation results over varied noise variables to quantify springback scatter and find robust process settings.
tags: []
sources:
- id: R0086
  resource: /references/R0086.md
  title: Improving Springback Compensation for High-Strength Steels (virtual springback compensation)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Statistical evaluation of stochastic simulation results over varied noise variables to quantify springback scatter and find robust process settings.

# Key facts

- Noise variables such as friction, blank holder force, blank position and material properties are varied automatically within a user-defined range to run multiple simulations.[^R0086]
- Springback scatter is measured as the standard interquartile range (IQR) across the stochastic simulation results.[^R0086]
- Areas with large springback scatter lead to high reject rates and can be improved by process parameter changes or part/die modifications.[^R0086]

# Related concepts

- [springback](/springback_residual/springback.md)
- [process robustness](/process_design_simulation/process-robustness.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [friction](/tribology/friction.md)
- [stochastic simulation](/process_design_simulation/stochastic-simulation.md)

[^R0086]: Improving Springback Compensation for High-Strength Steels (virtual springback compensation) (2008), p. 2, 3
