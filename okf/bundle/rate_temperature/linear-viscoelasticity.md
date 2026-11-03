---
type: Model
title: linear viscoelasticity
description: A limiting case of the flow potential framework in which the potential is quadratic in stress, giving ellipsoidal potential surfaces translated by a rest stress.
tags: []
sources:
- id: R0281
  resource: /references/R0281.md
  title: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A limiting case of the flow potential framework in which the potential is quadratic in stress, giving ellipsoidal potential surfaces translated by a rest stress.

# Key facts

- Linear viscoelasticity results when the shear rate on each slip system is linear in resolved shear stress, making the flow potential a quadratic function of stress with concentric ellipsoidal constant potential surfaces centered at the rest stress.[^R0281]
- The ellipsoid orientation matrix equals the initial slope of the creep compliance matrix, so the rest stress is given by a convolution of the creep compliance with past stress history.[^R0281]

# Equations

- $\Omega(\sigma)=\tfrac{1}{2}(\sigma-R):\beta:(\sigma-R)$ — Quadratic flow potential with rest stress R and compliance-like symmetric tensor beta; sigma is stress.[^R0281]
- $R_{ij}=-[C_{ijkl}(0)]^{-1}\int_0^t C_{klmn}(t-\tau)\dot{\sigma}_{mn}(\tau)\,d\tau$ — Rest stress from creep compliance C(t) and stress history; R_ij is the rest stress, C_ijkl(0) the initial compliance slope.[^R0281]

# Related concepts

- [flow potential](/plasticity/flow-potential.md)
- [transient creep](/rate_temperature/transient-creep.md)

[^R0281]: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals (1970), p. 6, 7
