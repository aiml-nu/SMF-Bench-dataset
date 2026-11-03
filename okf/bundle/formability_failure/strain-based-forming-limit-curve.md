---
type: Model
title: strain based forming limit curve
description: Standard tearing criterion plotting major versus minor in-plane strain at failure; obtained from dome height tests with varying widths (Keeler method) and predicted by the Marciniak-Kuczynski model.
tags: []
sources:
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Standard tearing criterion plotting major versus minor in-plane strain at failure; obtained from dome height tests with varying widths (Keeler method) and predicted by the Marciniak-Kuczynski model.

# Key facts

- If the strain state at a location lies above the forming limit curve, the material is expected to fail by tearing.[^R0296]
- The strain based FLC shows significant strain path dependence, so prestrain shifts its location and changes its shape.[^R0296]
- Using the strain based FLD in FEM for multiple strain paths requires tracking strain paths in each element, which greatly increases computation time.[^R0296]

# Related concepts

- [strain path dependence](/plasticity/strain-path-dependence.md)
- [prestrain](/hardening_microstructure/prestrain.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [stress based forming limit diagram](/formability_failure/stress-based-forming-limit-diagram.md)

[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 14, 15, 16
