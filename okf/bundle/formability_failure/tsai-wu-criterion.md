---
type: Model
title: tsai-wu criterion
description: General polynomial failure criterion for composites with linear and quadratic stress terms and an interaction term, able to distinguish tension from compression.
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

General polynomial failure criterion for composites with linear and quadratic stress terms and an interaction term, able to distinguish tension from compression.

# Key facts

- Tsai-Wu includes both linear and quadratic stress terms, so it can distinguish tension from compression and account for broader stress interactions.[^R0061]
- Tsai-Wu gives a more realistic failure prediction than Tsai-Hill but requires additional material data, including combined-loading tests.[^R0061]
- Tsai-Wu is generally preferred for general composite failure analysis.[^R0061]

# Equations

- $F_1\sigma_1+F_2\sigma_2+F_{11}\sigma_1^2+F_{22}\sigma_2^2+2F_{12}\sigma_1\sigma_2\leq 1$ — Tsai-Wu failure criterion; F1,F2 linear coefficients, F11,F22 quadratic coefficients, F12 interaction coefficient, σ1,σ2 principal stresses[^R0061]

# Related concepts

- [tsai-hill criterion](/formability_failure/tsai-hill-criterion.md)
- [anisotropy](/plasticity/anisotropy.md)
- [factor of safety](/safety/factor-of-safety.md)

[^R0061]: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment (2025), p. 3, 9, 10
