---
type: Operation
title: surface superposition contour method
description: Extension of the contour method that determines multiple stress components on the cut plane by combining contour-derived change stresses with surface stresses measured on the cut face by X-ray or hole drilling.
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

Extension of the contour method that determines multiple stress components on the cut plane by combining contour-derived change stresses with surface stresses measured on the cut face by X-ray or hole drilling.

# Key facts

- Using one cut, multiple stress components on the cut plane can be found: the normal stress comes from the contour alone, while other in-plane stresses and shear stress need surface measurements added by superposition.[^R0314]
- The cutting process induces stresses in a thin surface layer, which must be removed by a stress-free process such as electrochemical layer removal before surface stress measurement.[^R0314]
- Surface stress measurements from this method are more sensitive to local plasticity than subsurface measurements, since change stresses are largest on the cut surface.[^R0314]
- If in-plane stresses of opposite sign to the normal stress exist, the remaining surface stresses can increase in magnitude and potentially exceed yield, but this is expected to be infrequent.[^R0314]

# Equations

- $\sigma^{A}_{y}(0,y,z)=\sigma^{B}_{y}(0,y,z)+\sigma^{C}_{y}(0,y,z)$ — Original in-plane stress on the cut plane equals the surface-measured stress plus the contour-derived change stress; similar relations hold for sigma_z and shear stress tau_yz[^R0314]

# Related concepts

- [contour method](/testing_characterisation/contour-method.md)
- [superposition principle for residual stress](/testing_characterisation/superposition-principle-for-residual-stress.md)
- [x-ray diffraction](/testing_characterisation/x-ray-diffraction.md)
- [hole drilling](/testing_characterisation/hole-drilling.md)

[^R0314]: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition (2011), p. 4, 9, 10, 11
