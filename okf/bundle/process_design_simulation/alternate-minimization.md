---
type: Operation
title: alternate minimization
description: Numerical solution strategy that solves for displacement and phase field in turn with the other held fixed, repeating until the coupled system converges.
tags: []
sources:
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical solution strategy that solves for displacement and phase field in turn with the other held fixed, repeating until the coupled system converges.

# Key facts

- In the implementation, middle iteration loops check the change of the phase field against a tolerance, and structure inner and outer iteration loops update explicit constitutive parameters to obtain the displacement field.[^R0113]

# Related concepts

- [phase field damage model](/formability_failure/phase-field-damage-model.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 151, 152
