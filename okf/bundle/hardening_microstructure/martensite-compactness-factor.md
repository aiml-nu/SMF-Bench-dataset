---
type: Property
title: martensite compactness factor
description: Proposed measure of how dispersed or clustered martensite islands are in a single-layer RVE, computed from root-mean-square distances between martensite elements.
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

Proposed measure of how dispersed or clustered martensite islands are in a single-layer RVE, computed from root-mean-square distances between martensite elements.

# Key facts

- The martensite compactness factor is defined as a root-mean-square distance measure over martensite elements in the RVE, intended to relate phase morphology to the simulated results.[^R0003]

# Equations

- $MCF=\sqrt{\frac{1}{n+1}\sum_{j=1}^{n+1}\left(\sqrt{\frac{1}{n}\sum_{i=1}^{n}d_i}\right)}$ — Martensite compactness factor from distances d_i between martensite elements; n number of martensite elements[^R0003]

# Related concepts

- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [strain heterogeneity](/formability_failure/strain-heterogeneity.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 70, 71
