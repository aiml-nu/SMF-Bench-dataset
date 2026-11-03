---
type: Process
title: computer aided engineering simulation
description: Using finite element software such as DYNAFORM to simulate drawing and springback of sheet metal parts before die manufacture.
tags: []
sources:
- id: R0082
  resource: /references/R0082.md
  title: The Stamping Springback Compensation Technology Study for An Auto B Pillar
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Using finite element software such as DYNAFORM to simulate drawing and springback of sheet metal parts before die manufacture.

# Key facts

- DYNAFORM simulated the drawing with dynamic explicit algorithm and the springback step with static implicit algorithm, balancing solving efficiency and springback accuracy.[^R0082]
- Die and punch surfaces were exported as IGS files, the punch was offset by the blank thickness, and blank and blank holder were modelled as shells.[^R0082]

# Related concepts

- [springback](/springback_residual/springback.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0082]: The Stamping Springback Compensation Technology Study for An Auto B Pillar (2018), p. 3, 4
