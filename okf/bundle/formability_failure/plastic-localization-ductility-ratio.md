---
type: Model
title: plastic localization ductility ratio
description: Vertex-model prediction that plane strain ductility relative to axisymmetric ductility falls with increasing strain hardening exponent.
tags: []
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Vertex-model prediction that plane strain ductility relative to axisymmetric ductility falls with increasing strain hardening exponent.

# Key facts

- For power-law hardening, the vertex model predicts the plane strain to axisymmetric ductility ratio as a function of hardening exponent N, with plane strain ductility at critical strain given by sqrt(3)/2 times sqrt(N(1-N)).[^R0455]
- Clausing's data for seven structural steels show the ductility ratio falling from 0.72 for mild steel to 0.17 for an 1770 MPa steel as strength rises.[^R0455]

# Equations

- $\frac{\varepsilon_{1,plane}}{\varepsilon_{1,axisym}}=\frac{\sqrt{3N}}{\sqrt{1+3N}}$ — Ratio of plane strain to axisymmetric critical strains for power-law hardening with exponent N.[^R0455]

# Related concepts

- [strain localization](/formability_failure/strain-localization.md)
- [limit strain](/formability_failure/limit-strain.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 252, 253
