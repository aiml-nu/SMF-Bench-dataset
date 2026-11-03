---
type: Property
title: third deviatoric stress invariant
description: Scalar J3 of the deviatoric stress tensor; in pressure-insensitive metal yield models, its odd powers capture tension-compression asymmetry and Lode angle dependence.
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

Scalar J3 of the deviatoric stress tensor; in pressure-insensitive metal yield models, its odd powers capture tension-compression asymmetry and Lode angle dependence.

# Key facts

- For pressure-insensitive metals with tension-compression asymmetry, the yield function must be an odd function of J3 (or of the deviatoric principal stresses), while the dependence on the first stress invariant is neglected.[^R0043]
- Isotropic generalized plasticity models add J3 dependence to J2 to capture the full plastic stress-strain field; the Lode parameter 27J3/(2 sigma_vm^3) characterizes stress state.[^R0043]

# Equations

- $J_3=\frac{1}{3}s_{ij}s_{jk}s_{ki}$ — Third deviatoric stress invariant from the deviatoric stress components s_ij (standard definition; document gives a form with the same role).[^R0043]

# Related concepts

- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [lode parameter](/formability_failure/lode-parameter.md)
- [yield surface](/plasticity/yield-surface.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 31, 32, 41, 42
