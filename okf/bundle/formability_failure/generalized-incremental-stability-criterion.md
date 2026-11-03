---
type: Model
title: generalized incremental stability criterion
description: Extension of the Hillier model to acute necking under principal triaxial loading, accounting for local boundary conditions and secondary hardening on transition to plane strain tension.
tags: []
sources:
- id: R0127
  resource: /references/R0127.md
  title: Novel Instability Framework to Predict Local Formability in 3rd Gen AHSS B-Pillar Technology Demonstrator
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Extension of the Hillier model to acute necking under principal triaxial loading, accounting for local boundary conditions and secondary hardening on transition to plane strain tension.

# Key facts

- The generalized incremental stability criterion (GISC) is valid for principal triaxial loading and accounts for the boundary condition of the deformation process.[^R0127]
- Localization is assumed to occur through a stable transition where the rate of strain path change is governed by the major stress increment to maintain neutral stability.[^R0127]
- The transition to plane strain tension provides secondary hardening that delays acute necking.[^R0127]

# Equations

- $\frac{\partial \sigma_1}{\partial \varepsilon_{eq}}\ldots \geq 0 \text{ (GISC form)}$ — Generalized incremental stability criterion; involves major stress sigma_1, equivalent stress sigma_eq, equivalent strain epsilon_eq, ratio of major stress to equivalent stress k_rho and in-plane strain ratio rho.[^R0127]

# Related concepts

- [neutral incremental stability](/formability_failure/neutral-incremental-stability.md)
- [hillier instability framework](/formability_failure/hillier-instability-framework.md)
- [plane strain tension](/plasticity/plane-strain-tension.md)

[^R0127]: Novel Instability Framework to Predict Local Formability in 3rd Gen AHSS B-Pillar Technology Demonstrator (2022), p. 9
