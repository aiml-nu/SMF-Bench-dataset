---
type: Model
title: hillier instability framework
description: 'General physically derived instability criterion for arbitrary loading: instability occurs when the second-order plastic work rate vanishes, found by intersecting a critical subtangent with the hardening curve.'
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

General physically derived instability criterion for arbitrary loading: instability occurs when the second-order plastic work rate vanishes, found by intersecting a critical subtangent with the hardening curve.

# Key facts

- Instability in the Hillier framework occurs when the second order plastic work rate vanishes, evaluated as the intersection of the critical subtangent with the material hardening curve.[^R0127]
- The critical subtangent depends on boundary conditions, and classical 2D models of Considere and Swift are special cases of the Hillier framework.[^R0127]
- The Hillier framework is limited to diffuse necking but gives insight into how tool contact affects instability.[^R0127]

# Equations

- $\frac{\partial \sigma_{eq}}{\partial \varepsilon_{eq}}\, d\varepsilon_{eq} \ldots$ — Simplified instability condition from the Hillier framework relating equivalent stress and strain increments with applied load and contact area terms; symbols: sigma_eq equivalent stress, epsilon_eq equivalent strain, N normal vector, A contact area, F applied load, delta denotes increment.[^R0127]

# Related concepts

- [contact pressure](/tribology/contact-pressure.md)
- [necking](/formability_failure/necking.md)
- [forming limit surface](/formability_failure/forming-limit-surface.md)
- [considere criterion](/formability_failure/considere-criterion.md)
- [swift criterion](/formability_failure/swift-criterion.md)

[^R0127]: Novel Instability Framework to Predict Local Formability in 3rd Gen AHSS B-Pillar Technology Demonstrator (2022), p. 5
