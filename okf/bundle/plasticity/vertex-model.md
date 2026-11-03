---
type: Model
title: vertex model
description: Yield surface with a corner (vertex) that allows deformation theory to predict localized necking in biaxial tension and a plane strain to axisymmetric ductility ratio consistent with experiments.
tags: []
sources:
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Yield surface with a corner (vertex) that allows deformation theory to predict localized necking in biaxial tension and a plane strain to axisymmetric ductility ratio consistent with experiments.

# Key facts

- A deformation theory with a vertex on the yield surface predicts localized necking in biaxial tension, with limit strains more in accord with experiments than the M-K analysis.[^R0456]
- For a plane strain state with small strength differential effect the critical hardening rate from the vertex model is about 0.05 times the flow stress, far below the classical Prandtl-Reuss result.[^R0456]

# Equations

- $h_{crit}=\frac{(1+\nu)^2}{24(1-\nu)}(SD)^2G+\frac{1+\nu}{\sqrt{3}}(SD)\sigma_e$ — Critical hardening rate for plane strain localization with strength differential effect SD, shear modulus G, Poisson ratio nu and effective stress sigma_e (approximate form)[^R0456]

# Related concepts

- [localization of plastic flow](/formability_failure/localization-of-plastic-flow.md)
- [strength differential effect](/plasticity/strength-differential-effect.md)
- [necking](/formability_failure/necking.md)

[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 256, 259
