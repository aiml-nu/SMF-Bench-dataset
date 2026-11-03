---
type: Practice
title: grain discretization size effect
description: Finer element discretization of the RVE increases local deformation gaps but barely changes the overall stress-strain response, while greatly raising computational cost.
tags: []
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Finer element discretization of the RVE increases local deformation gaps but barely changes the overall stress-strain response, while greatly raising computational cost.

# Key facts

- Refining the grain (element) size from 0.49 to 0.247 micrometres had insignificant effect on the stress-strain response of the dual-phase model in tension and compression, but increased max and min strain gaps and misorientation discrepancies.[^R0003]
- Reducing element size is computationally expensive and does not materially change the predicted experimental response.[^R0003]

# Related concepts

- [strain localization](/formability_failure/strain-localization.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 128, 129
