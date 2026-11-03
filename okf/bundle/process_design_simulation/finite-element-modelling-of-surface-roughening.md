---
type: Model
title: finite element modelling of surface roughening
description: Crystal plasticity and FEM models predict grain-scale surface roughening in tension and double rolling and plastic instability in clad rolling and ARB.
tags: []
sources:
- id: R0517
  resource: /references/R0517.md
  title: A review on plastic deformation induced surface/interface roughening of sheet metallic materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Crystal plasticity and FEM models predict grain-scale surface roughening in tension and double rolling and plastic instability in clad rolling and ARB.

# Key facts

- A 3D crystal plasticity FEM model predicted surface roughness of ferritic stainless steel under uniaxial tension in good agreement with experiment, while 2D models overestimated roughness by ignoring out-of-plane grain interactions.[^R0517]
- Smaller grain size suppresses surface roughening in crystal plasticity simulations of Cu foils and Ti because it refines the shear band net.[^R0517]
- In double rolling simulations, more grains through the thickness gave larger surface roughness, though simulated roughness exceeded experimental values.[^R0517]

# Equations

- $H = H_{mid}\left(\frac{Y}{Y_{mid}}\right)^2$ — Grain hardening modulus H scaled from the middle value by the square of grain yield stress ratio Y/Y_mid, reflecting Taylor factor scaling.[^R0517]

# Related concepts

- [surface roughening](/formability_failure/surface-roughening.md)
- [shear band](/formability_failure/shear-band.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [grain size](/hardening_microstructure/grain-size.md)

[^R0517]: A review on plastic deformation induced surface/interface roughening of sheet metallic materials (2021), p. 22, 23, 24
