---
type: Practice
title: springback database
description: Numerically generated lookup of springback over target angles and flow-curve variants, used to avoid running a new simulation for every batch.
tags: []
sources:
- id: R0092
  resource: /references/R0092.md
  title: Springback compensation for spring steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerically generated lookup of springback over target angles and flow-curve variants, used to avoid running a new simulation for every batch.

# Key facts

- Running a simulation for every new material batch would be very time-consuming, so a database is generated numerically covering springback at various bending angles and flow-curve variations.[^R0092]
- For a new batch, the expected springback is interpolated from the database using the flow curve identified from its three-point bending test, and the tool travel for the target angle is derived from the tool kinematics.[^R0092]

# Related concepts

- [flow curve](/hardening_microstructure/flow-curve.md)
- [numerical springback prediction](/process_design_simulation/numerical-springback-prediction.md)
- [tool travel](/tooling_equipment/tool-travel.md)
- [springback](/springback_residual/springback.md)

[^R0092]: Springback compensation for spring steels (2024), p. 3
