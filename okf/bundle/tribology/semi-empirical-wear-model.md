---
type: Model
title: semi-empirical wear model
description: Wear models that combine physical insight with parameters fitted to experimental data, such as wheel-rail and brittle material wear relations.
tags: []
sources:
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Wear models that combine physical insight with parameters fitted to experimental data, such as wheel-rail and brittle material wear relations.

# Key facts

- A semi-empirical wheel-rail wear formula relates wear rate to damaged layer depth and peak shear stress, with material constants fitted by minimizing squared errors; it captures both mild (linear) and severe (superlinear) regimes.[^R0023]
- For brittle materials such as silicon nitride and alumina, wear rate scales as a power of a dimensionless severity parameter Sc with exponent n = 5.46 and prefactor 1.56e-5, reflecting fracture-dominated wear.[^R0023]

# Equations

- $\text{Wear rate} = k_1 z_0 + k_2 \tau^{k_3}$ — Semi-empirical wheel-rail wear rate; z0 is damaged layer depth, tau is peak shear stress, k1, k2, k3 are material-pair constants.[^R0023]
- $\text{Wear rate} = \alpha \cdot Sc^{n}, \quad Sc = P_m \sqrt{R_{max}/K_{IC}}$ — Brittle-material wear law; Pm average Hertzian pressure, Rmax average maximum roughness of worn surface, KIC fracture toughness, alpha and n fitted constants.[^R0023]

# Related concepts

- [archard wear model](/tribology/archard-wear-model.md)
- [fracture toughness](/formability_failure/fracture-toughness.md)

[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 14
