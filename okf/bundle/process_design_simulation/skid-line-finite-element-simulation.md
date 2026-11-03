---
type: Process
title: skid line finite element simulation
description: Numerical prediction of skid lines using a static implicit model with shell elements and skid line criteria based on contact pressure and reverse bending strain.
tags: []
sources:
- id: R0514
  resource: /references/R0514.md
  title: Criteria for Predicting Skid Line by Simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical prediction of skid lines using a static implicit model with shell elements and skid line criteria based on contact pressure and reverse bending strain.

# Key facts

- A skid line is predicted in simulation when both surface curvature-related limit and contact pressure limit are exceeded at the same position on the sheet.[^R0514]
- Simulation used AutoForm with a static implicit algorithm, bending enhanced membrane elements, and adaptive meshing; the reverse bending strain simulation matched experiment, validating the model.[^R0514]

# Related concepts

- [skid line](/quality_defects/skid-line.md)
- [contact pressure](/tribology/contact-pressure.md)
- [reverse bending strain](/formability_failure/reverse-bending-strain.md)
- [barlat yield criterion](/plasticity/barlat-yield-criterion.md)

[^R0514]: Criteria for Predicting Skid Line by Simulation (2017), p. 5, 12
