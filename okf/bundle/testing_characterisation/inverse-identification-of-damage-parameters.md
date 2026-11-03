---
type: Test Method
title: inverse identification of damage parameters
description: Fitting damage model parameters by minimising least-squares difference between simulated and measured tensile load-displacement curves.
tags: []
sources:
- id: R0058
  resource: /references/R0058.md
  title: Numerical analysis of failure in sheet metal forming with experimental validation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fitting damage model parameters by minimising least-squares difference between simulated and measured tensile load-displacement curves.

# Key facts

- Damage parameters are identified by minimising a least-squares cost function between simulated and experimental tensile load responses, using a central composite design around a starting point.[^R0058]
- Four to six damage parameters must be identified, depending on the nucleation model; the explicit code with mass scaling needs care to avoid inertia effects.[^R0058]

# Equations

- $Q(p) = \sum_{i=1}^{n} \left[F_i^{sim}(p) - F_i^{exp}\right]^2$ — Least-squares cost function: p damage parameters, F^sim and F^exp simulated and experimental loads, n number of points.[^R0058]

# Related concepts

- [gurson model](/formability_failure/gurson-model.md)
- [void coalescence](/formability_failure/void-coalescence.md)

[^R0058]: Numerical analysis of failure in sheet metal forming with experimental validation (2001), p. 7, 10, 11
