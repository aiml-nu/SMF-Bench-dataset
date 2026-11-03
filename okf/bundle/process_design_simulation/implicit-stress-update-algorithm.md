---
type: Operation
title: implicit stress update algorithm
description: Numerical return-mapping procedure in finite element codes that computes stress from strain increments by trial stress and plastic correction using Newton-Raphson iterations.
tags: []
sources:
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical return-mapping procedure in finite element codes that computes stress from strain increments by trial stress and plastic correction using Newton-Raphson iterations.

# Key facts

- Fully implicit integration is preferred over explicit integration because it is unconditionally stable.[^R0324]
- The trial stress is computed elastically outside the yield surface and then returned to the yield surface by a plastic corrector solved with Newton-Raphson iterations.[^R0324]
- Commercial finite element codes are displacement driven, so stress is found from the discretised strain split into elastic and plastic parts.[^R0324]

# Equations

- $\sigma^{tr}=\sigma_n+\Delta\varepsilon\, C^e$ — Trial stress from last converged stress plus elastic strain increment times elastic stiffness; sigma_n is stress at last converged step.[^R0324]

# Related concepts

- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [Newton-Raphson iteration](/process_design_simulation/newton-raphson-iteration.md)

[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 4
