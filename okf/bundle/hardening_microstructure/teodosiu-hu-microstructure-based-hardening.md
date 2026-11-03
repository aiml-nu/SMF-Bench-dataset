---
type: Model
title: teodosiu-hu microstructure-based hardening
description: Advanced physically based model using planar persistent dislocation structures (PPDS) to reproduce Bauschinger effect, hardening stagnation and resumption after strain-path change.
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

Advanced physically based model using planar persistent dislocation structures (PPDS) to reproduce Bauschinger effect, hardening stagnation and resumption after strain-path change.

# Key facts

- The model uses four internal state variables and reproduces the Bauschinger effect as well as hardening stagnation and resumption at large deformation.[^R0294]
- The strain-path change indicator evolves between 0 for orthogonal loading and 1 for monotonic or reverse loading.[^R0294]
- Its classical form loses accuracy in monotonic loading compared with isotropic hardening, and reducing this loss by weighting tests trades off the benefits under strain-path change.[^R0294]

# Related concepts

- [planar persistent dislocation structures](/hardening_microstructure/planar-persistent-dislocation-structures.md)
- [strain-path dependent hardening](/hardening_microstructure/strain-path-dependent-hardening.md)
- [self-compensated model](/hardening_microstructure/self-compensated-model.md)

[^R0294]: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading (2021), p. 4, 5, 6
