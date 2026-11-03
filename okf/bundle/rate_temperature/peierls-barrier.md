---
type: Phenomenon
title: peierls barrier
description: Short-range obstacle to dislocation motion in BCC metals; overcoming it by thermal activation makes flow stress strongly temperature and rate dependent.
tags: []
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Short-range obstacle to dislocation motion in BCC metals; overcoming it by thermal activation makes flow stress strongly temperature and rate dependent.

# Key facts

- In BCC metals the thermally activated glide velocity is governed by the work done by effective stress overcoming the Peierls barrier in the athermal long-range stress field.[^R0003]
- Thermally activated velocity is nonzero only when effective and shear stresses are both positive, and it increases exponentially with effective stress times activation volume over kT.[^R0003]

# Equations

- $v^\alpha_{th}=v_0 d^\alpha\exp\left(-\frac{Q_{Pei}}{k_BT}\right)\exp\left(\frac{\tau_{eff}^\alpha V^\alpha}{k_BT}\right)$ — Thermally activated glide velocity; v0 attack frequency, d jump distance, Q_Pei Peierls activation energy, kB Boltzmann constant, T temperature, V activation volume[^R0003]

# Related concepts

- [orowan equation](/plasticity/orowan-equation.md)
- [activation volume](/rate_temperature/activation-volume.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 42
