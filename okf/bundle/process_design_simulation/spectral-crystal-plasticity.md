---
type: Model
title: spectral crystal plasticity
description: Database approach storing Taylor-type per-grain solutions as Fourier coefficients over orientation space, enabling fast retrieval in FE analyses.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Database approach storing Taylor-type per-grain solutions as Fourier coefficients over orientation space, enabling fast retrieval in FE analyses.

# Key facts

- SCP precomputes per-grain Taylor-type solutions for many orientations and strain rates and stores them as spectral coefficients, so results are retrieved without new crystal plasticity calculations.[^R0407]
- SCP is hardly extendable to internal variable hardening models because building the coefficient database would require exploring a high dimensional space.[^R0407]

# Related concepts

- [full constraints Taylor model](/hardening_microstructure/full-constraints-taylor-model.md)
- [yield locus](/plasticity/yield-locus.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 106, 107
