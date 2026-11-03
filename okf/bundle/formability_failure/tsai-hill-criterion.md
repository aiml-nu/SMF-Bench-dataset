---
type: Model
title: tsai-hill criterion
description: Quadratic failure criterion for anisotropic composites, derived from von Mises, using tensile and compressive strengths in the two principal directions.
tags: []
sources:
- id: R0061
  resource: /references/R0061.md
  title: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Quadratic failure criterion for anisotropic composites, derived from von Mises, using tensile and compressive strengths in the two principal directions.

# Key facts

- The Tsai-Hill criterion is derived from the von Mises yield criterion and uses a purely quadratic formulation, so it is simple to implement.[^R0061]
- Tsai-Hill does not distinguish between tensile and compressive strength and lacks full interaction terms, but needs fewer material constants than Tsai-Wu.[^R0061]
- Tsai-Hill is often preferred for fibre-dominated failures.[^R0061]

# Equations

- $\left(\frac{\sigma_1}{\sigma_t}\right)^2+\left(\frac{\sigma_2}{\sigma_c}\right)^2-\frac{\sigma_1\sigma_2}{\sigma_t\sigma_c}\leq 1$ — Tsai-Hill failure check; σt tensile and σc compressive yield strength; failure when left side reaches 1[^R0061]

# Related concepts

- [tsai-wu criterion](/formability_failure/tsai-wu-criterion.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [anisotropy](/plasticity/anisotropy.md)

[^R0061]: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment (2025), p. 3, 9
