---
type: Equation
title: first convexity condition of GYS
description: The trace of the Hessian must be non-negative; for the GYS model it reduces to a condition on the Lode parameter and the yield ratios.
tags: []
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The trace of the Hessian must be non-negative; for the GYS model it reduces to a condition on the Lode parameter and the yield ratios.

# Key facts

- For the GYS flow rule the Hessian is singular (det H = 0) because the flow rule is isochoric, so only the trace and the sum of principal minors need checking; the sum of principal minors is always zero for GYS, so only the trace condition matters.[^R0043]
- At a compression to tension ratio of 1, convexity for all Lode parameters occurs only when the pure-shear to tension ratio lies between 0.545 and 0.611.[^R0043]
- The von Mises model fixes the pure-shear to tension ratio at 0.577 and the compression to tension ratio at 1; the GYS model covers about 5 percent more pure-shear ratio than this.[^R0043]
- The GYS convexity region is an area in the compression ratio versus shear ratio plane, giving more flexibility to fit experimental data than the von Mises, Drucker or Cazacu-Barlat models, whose convexity regions are a point or a curve.[^R0043]

# Equations

- $c_1+18c_3-8c_2(\mathrm{Lode})-35c_3(\mathrm{Lode})^2\geq 0$ — First GYS convexity condition; Lode is the Lode parameter in [-1,1] and c1,c2,c3 are the GYS coefficients.[^R0043]
- $H_{11}+H_{22}+H_{33}\geq 0$ — Trace of the Hessian of the yield function in principal stress space must be non-negative.[^R0043]

# Related concepts

- [convexity of yield surface](/plasticity/convexity-of-yield-surface.md)
- [GYS yield function](/plasticity/gys-yield-function.md)
- [lode parameter](/formability_failure/lode-parameter.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 68, 69, 77, 79, 80, 85, 86
