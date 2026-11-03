---
type: Model
title: superposition principle for residual stress
description: Bueckner-based superposition that recovers pre-cut residual stresses by adding post-cut measured stresses to the change stress computed from the contour method finite element analysis.
tags: []
sources:
- id: R0314
  resource: /references/R0314.md
  title: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Bueckner-based superposition that recovers pre-cut residual stresses by adding post-cut measured stresses to the change stress computed from the contour method finite element analysis.

# Key facts

- Original residual stress equals the partially relaxed stress measured after cutting plus the change stress calculated from the contour method analysis, assuming elastic behaviour.[^R0314]
- The change stress is the stress that was relaxed by the sectioning and is obtained by forcing the cut surface back to its original flat shape in a stress-free body.[^R0314]
- A single 3D elastic finite element analysis supplies the change stress for all components, used both for normal stress reconstruction, for other stress components by superposition, and for identifying regions unaffected by sectioning.[^R0314]
- Locations where the change stress is negligible are unaffected by sectioning, so measurements there give original stresses without superposition.[^R0314]

# Equations

- $\sigma_A(x,y,z)=\sigma_B(x,y,z)+\sigma_C(x,y,z)$ — sigma_A is original stress, sigma_B is stress remaining after cutting (measured), sigma_C is change stress from sectioning (from FE analysis)[^R0314]

# Related concepts

- [contour method](/testing_characterisation/contour-method.md)
- [residual stress](/springback_residual/residual-stress.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [stress relaxation](/springback_residual/stress-relaxation.md)

[^R0314]: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition (2011), p. 2, 3
