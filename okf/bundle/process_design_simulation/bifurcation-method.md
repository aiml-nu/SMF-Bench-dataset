---
type: Model
title: bifurcation method
description: Plastic bifurcation analysis that gives a critical wrinkling stress from incremental plane-stress moduli and sheet curvature radii.
tags: []
sources:
- id: R0388
  resource: /references/R0388.md
  title: Analytical model for the prediction of wrinkling of rear pressure bulkheads
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Plastic bifurcation analysis that gives a critical wrinkling stress from incremental plane-stress moduli and sheet curvature radii.

# Key facts

- Bifurcation analysis yields a critical wrinkling stress for simple geometries; a simplified form applies to surfaces without contact, which is considered more realistic for creep forming where vacuum load gradually increases curvature.[^R0388]
- The incremental moduli depend on the tangent modulus Et and the secant modulus Es at the equivalent stress level; the Poisson's ratio is treated through the flow or deformation theory.[^R0388]

# Equations

- $\sigma_{1cr}=\frac{1}{\sqrt{3}}\frac{t}{R_2}\frac{2\sqrt{2}L_{11}\left(\frac{R_2}{R_1}\right)^2+3L_{11}L_{22}+4L_{11}L_{12}\frac{R_2}{R_1}-L_{12}^2}{}$ — Critical wrinkling stress in direction 1 for a double-curved surface; t sheet thickness, R1 and R2 principal radii of curvature, Lij plane-stress incremental moduli.[^R0388]
- $\sigma_e=\sqrt{\sigma_1^2-\sigma_1\sigma_2+\sigma_2^2}$ — Effective (von Mises type) stress from principal stresses sigma1 and sigma2.[^R0388]

# Related concepts

- [wrinkling](/quality_defects/wrinkling.md)
- [energy method](/process_design_simulation/energy-method.md)
- [plate thickness](/plasticity/plate-thickness.md)

[^R0388]: Analytical model for the prediction of wrinkling of rear pressure bulkheads (2014), p. 16, 17
