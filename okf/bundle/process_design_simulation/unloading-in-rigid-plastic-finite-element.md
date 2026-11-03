---
type: Phenomenon
title: unloading in rigid-plastic finite element
description: Numerical difficulty where rigid-plastic FE material elements unload, which the rigid-plastic constitutive law cannot represent directly; handled with a two-stage hardening law.
tags: []
sources:
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical difficulty where rigid-plastic FE material elements unload, which the rigid-plastic constitutive law cannot represent directly; handled with a two-stage hardening law.

# Key facts

- Unloading typically occurs at the start of the punch stroke, when deformation changes from stretching to drawing, and when elements lose load-bearing capacity due to geometry changes.[^R0578]
- A two-stage hardening law with a linear segment near zero strain, controlled by an incremental effective strain tolerance of about 0.001, is used for unloading elements.[^R0578]
- Quasi-elastic unloading in rigid-plastic codes is not physically realistic because plastic normality, not Hooke's law, sets the strain direction, and accumulated error can become significant in deep drawing with low draw-in forces.[^R0578]

# Related concepts

- [rigid-plastic finite element method](/process_design_simulation/rigid-plastic-finite-element-method.md)
- [hardening law](/hardening_microstructure/hardening-law.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 34, 35
