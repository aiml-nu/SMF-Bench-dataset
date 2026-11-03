---
type: Equipment
title: roller hearth furnace
description: Gas-fired or electric conveyor furnace used to heat sheet blanks for press hardening; slow, space-intensive and wasteful at standby.
tags: []
sources:
- id: R0546
  resource: /references/R0546.md
  title: Ecological and Economic Feasibility of Inductive Heating for Sustainable Press Hardening Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Gas-fired or electric conveyor furnace used to heat sheet blanks for press hardening; slow, space-intensive and wasteful at standby.

# Key facts

- Roller hearth furnaces can reach lengths of up to 40 m to meet the required good-mass flow, giving high space requirements.[^R0546]
- About 21.3% of natural gas combustion energy is lost as exhaust gas waste heat, and diffuse surface losses are at least 54%, independent of mass flow.[^R0546]
- Furnaces are often kept heated during production stops, causing high energy demand in non-value-adding times; the specific energy demand rises with standby share.[^R0546]

# Equations

- $\dot{V}_{ng}=92.9\cdot\dot{m}+24.3$ — Natural gas volume flow in m3/h of the roller hearth furnace as a function of good-mass flow m-dot in kg/s, with 24.3 m3/h standby flow (R^2 = 0.982).[^R0546]
- $e_f=10.14\cdot[\dot{V}_{ng}\cdot u+24.3\cdot(1-u)]/\dot{m}$ — Specific furnace energy in kWh/kg; u is utilisation rate, 10.14 kWh/m3 the calorific value of natural gas, m-dot the good-mass flow.[^R0546]

# Related concepts

- [induction heating](/rate_temperature/induction-heating.md)
- [standby operation](/process_design_simulation/standby-operation.md)
- [good-mass flow](/process_design_simulation/good-mass-flow.md)
- [press hardening](/hardening_microstructure/press-hardening.md)

[^R0546]: Ecological and Economic Feasibility of Inductive Heating for Sustainable Press Hardening Processes (2023), p. 3, 4, 5, 8
