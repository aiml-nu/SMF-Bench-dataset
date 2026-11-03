---
type: Model
title: swift-voce isotropic hardening
description: Isotropic hardening law combining a Swift power law with a Voce saturation law, widely used for large-strain hardening of sheet steels.
tags: []
sources:
- id: R0294
  resource: /references/R0294.md
  title: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Isotropic hardening law combining a Swift power law with a Voce saturation law, widely used for large-strain hardening of sheet steels.

# Key facts

- The Swift-Voce combined law is a classical combination of a power law and a saturating law and is repeatedly identified as one of the most adequate isotropic laws for large-strain hardening of sheet metals, especially steels.[^R0294]
- Isotropic hardening models can accurately describe monotonic loading such as uniaxial tension and simple shear up to large strains but cannot capture the Bauschinger effect.[^R0294]

# Equations

- $R=R_0+R_{sv}$ — Yield surface size equals initial yield stress R0 plus isotropic hardening variable R_sv, combining Swift and Voce contributions.[^R0294]
- $\sigma_{y}=K(\varepsilon_0+\bar{\varepsilon}^{p})^{n}$ — Swift power law (structure of the Swift term) where K is strength coefficient, n strain hardening exponent and epsilon_0 pre-strain offset; the exact form is in the text as a power law of equivalent plastic strain.[^R0294]

# Related concepts

- [strain-path dependent hardening](/hardening_microstructure/strain-path-dependent-hardening.md)
- [yield surface](/plasticity/yield-surface.md)
- [monotonic loading](/testing_characterisation/monotonic-loading.md)

[^R0294]: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading (2021), p. 2, 5, 6
