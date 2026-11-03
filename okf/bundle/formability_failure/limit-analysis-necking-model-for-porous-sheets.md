---
type: Model
title: limit analysis necking model for porous sheets
description: A necking model without initial imperfection that tests localisation in virtual bands with increased porosity, using limit load and bifurcation conditions.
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

A necking model without initial imperfection that tests localisation in virtual bands with increased porosity, using limit load and bifurcation conditions.

# Key facts

- The limit analysis necking model uses the ellipsoidal Gurson model and tests localisation in virtual bands with various normals, accounting for the anisotropic void distribution that raises porosity inside the band.[^R0407]
- Incipient necking in this model requires both the limit load condition and a bifurcation condition for non-inclined bands.[^R0407]
- The void interspacing ratio is r = d_xy/d_z = (det(FF0)^{1/2}/(n F F0 F0^T F^T n))^{3/4}, relating band geometry to deformation gradient.[^R0407]

# Equations

- $r \equiv \frac{d_{xy}}{d_z}=\left(\frac{\sqrt{\det(FF_0)}}{n\cdot FF_0F_0^TF^Tn}\right)^{3/4}$ — Ratio of mean void interspacing in the band plane to that normal to the band, given deformation gradients F (current) and F0 (prior).[^R0407]

# Related concepts

- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [gurson tvergaard needleman model](/formability_failure/gurson-tvergaard-needleman-model.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [void coalescence](/formability_failure/void-coalescence.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 280, 281, 282, 283
