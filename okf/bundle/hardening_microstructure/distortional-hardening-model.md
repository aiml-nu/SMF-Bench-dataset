---
type: Model
title: distortional hardening model
description: A finite-plasticity model for evolving anisotropy that is designed to guarantee a convex yield surface and to capture yield surface distortion during large strains.
tags: []
sources:
- id: R0107
  resource: /references/R0107.md
  title: Modeling anisotropic yield surface evolution
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A finite-plasticity model for evolving anisotropy that is designed to guarantee a convex yield surface and to capture yield surface distortion during large strains.

# Key facts

- Many models for evolving anisotropy exist, but not all of them guarantee yield surface convexity; the proposed model guarantees a convex yield surface.[^R0107]
- Simple microstructural models motivate the model and indicate that the back-stress should not govern the direction of high curvature of the yield surface.[^R0107]
- The model was assessed against large-strain stress-strain data for perlitic steel after plastic shear deformation of gamma = 0.6 and fits the data well, including some data not used for calibration, though its predictive abilities have limitations.[^R0107]

# Related concepts

- [anisotropic yield surface evolution](/hardening_microstructure/anisotropic-yield-surface-evolution.md)
- [yield surface](/plasticity/yield-surface.md)
- [back stress](/hardening_microstructure/back-stress.md)
- [convexity of yield surface](/plasticity/convexity-of-yield-surface.md)

[^R0107]: Modeling anisotropic yield surface evolution (2021), p. 1
