---
type: Property
title: reformability index
description: A strain-path-sensitive index proposed to quantify the remaining formability of a deformed sheet on a scale from 0 (fully damaged) to 1 (healthy material).
tags: []
sources:
- id: R0292
  resource: /references/R0292.md
  title: 'Numerical assessment of residual formability in sheet metal products: Towards design for sustainability'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A strain-path-sensitive index proposed to quantify the remaining formability of a deformed sheet on a scale from 0 (fully damaged) to 1 (healthy material).

# Key facts

- The reformability index is scaled from 0 to 1, where 0 denotes fully damaged material and 1 denotes healthy material.[^R0292]
- The index is defined as the ratio of residual to original forming-limit area raised to an exponent B(beta), so that it accounts for the strain path through beta.[^R0292]
- The exponent B(beta) is modelled as a cubic polynomial in beta, whose four constants are found from B values at beta = 1, 1/2, 0 and -1/2, taken with the total effective plastic strain set at 70% of the limit strain in the beta = 0 direction.[^R0292]
- The index is strain-path-sensitive, unlike the path-independent PEPS measure it is built on, and a higher-order polynomial for B(beta) could improve the prediction.[^R0292]

# Equations

- $\Phi = \left(\frac{A_r}{A_0}\right)^{B(\beta)}$ — Reformability index: residual area A_r over original area A_0 raised to the strain-path exponent B(beta).[^R0292]
- $B(\beta) = C_3\beta^3 + C_2\beta^2 + C_1\beta^2 + C_0$ — Polynomial exponent for strain path beta with constants C0 to C3 (as printed in the source; the second-order term appears as beta squared twice).[^R0292]

# Related concepts

- [residual formability](/formability_failure/residual-formability.md)
- [polar effective plastic strain](/formability_failure/polar-effective-plastic-strain.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)

[^R0292]: Numerical assessment of residual formability in sheet metal products: Towards design for sustainability (2016), p. 4, 5, 6
