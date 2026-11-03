---
type: Model
title: chaboche combined hardening
description: Combined isotropic-kinematic hardening model with two Armstrong-Frederick backstress tensors, used to capture Bauschinger effect and reverse-loading response.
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

Combined isotropic-kinematic hardening model with two Armstrong-Frederick backstress tensors, used to capture Bauschinger effect and reverse-loading response.

# Key facts

- Using two backstress tensors improved predictions over the single-term Armstrong-Frederick model, and more than two are rarely needed.[^R0294]
- In the classical form, the combined model improves reverse shear predictions but is less accurate than isotropic hardening in uniaxial tension and simple shear.[^R0294]

# Equations

- $\dot{\alpha}_{1}=\dot{\mu}_{1}\,\dot{\varepsilon}^{p}-C_{1}\,\alpha_{1}\,\dot{\bar{\varepsilon}}^{p}\cdot\text{(Armstrong-Frederick form)}$ — Armstrong-Frederick type rate of backstress alpha1 with saturation parameter and dynamic recovery term; the document gives the general Armstrong-Frederick form with material parameters C and saturation values.[^R0294]

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [armstrong-frederick kinematic hardening](/hardening_microstructure/armstrong-frederick-kinematic-hardening.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)

[^R0294]: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading (2021), p. 4, 6
