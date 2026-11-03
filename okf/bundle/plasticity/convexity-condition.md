---
type: Equation
title: convexity condition
description: Requirement that the yield surface be convex, so that plastic work is dissipated and a unique solution exists, checked via positive semidefiniteness of the yield function Hessian.
tags:
- yield surface
- convexity
- hessian
- plasticity
- yield function
- anisotropy
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The convexity condition requires the yield surface to be convex. It is imposed because internal plastic work must be dissipated during plastic deformation, and it helps ensure a unique solution. In practice it is checked through positive semidefiniteness of the Hessian of the yield function.[^R0047][^R0047]

# Key facts
### Convexity checks
- Convexity is verified by checking that the Hessian of each two-stress sub-function is positive semidefinite, i.e. its eigenvalues are non-negative.[^R0047]
- The second convexity condition is that the sum of the principal minors of the Hessian of the yield function is non-negative.[^R0043]

### Limits on material parameters
- For the example material, the compression-to-tension yield ratio convexity limits were about 0.59 (minimum) and 1.69 (maximum).[^R0043]
- For the shear case, sqrt(3) times the shear-to-tension ratio is limited to about 1.0588 when the compression-to-tension ratio is 1.0.[^R0043]

### Behaviour in examples
- For AA2090-T3, the Cazacu 2018 yield function violated convexity in stress ranges near sigma1 and sigma2 around 125 to 200 MPa, whereas KV'12S remained convex across the checked range of +/-200 MPa.[^R0047]

# Equations
- $M_1+M_2+M_3\ge 0$, the second convexity condition, where $M_i$ are the principal minors of the Hessian of the yield function; the sum must be non-negative.[^R0043]

# Practical guidance
- Input data are automatically modified in the implementation to maintain convexity.[^R0043]
- Data outside the convex region are projected onto its boundary.[^R0043]

# Related concepts

- [generalized yield surface](/plasticity/generalized-yield-surface.md)
- [yield function](/plasticity/yield-function.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 112, 113, 114, 116, 130, 136
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 6, 13, 14
