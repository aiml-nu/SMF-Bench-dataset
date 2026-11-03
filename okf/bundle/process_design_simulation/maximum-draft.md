---
type: Property
title: maximum draft
description: Largest draft achievable in one rolling pass, set by friction coefficient and roll radius; a larger roll radius increases it.
tags: []
sources:
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Largest draft achievable in one rolling pass, set by friction coefficient and roll radius; a larger roll radius increases it.

# Key facts

- Rolling is feasible in one pass only if the maximum draft is at least the required draft; otherwise multiple passes are needed.[^R0403]
- Larger roll radius increases maximum draft but also increases rolling force and power.[^R0403]

# Equations

- $d_{max} = \mu^2 R$ — d_max maximum draft; mu friction coefficient; R roll radius[^R0403]
- $\text{Minimum passes} = \frac{d}{d_{max}}$ — minimum number of rolling passes, rounded up to a whole number[^R0403]

# Related concepts

- [draft](/process_design_simulation/draft.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [rolling](/process_design_simulation/rolling.md)

[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 96, 97
