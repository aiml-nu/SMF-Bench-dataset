---
type: Model
title: swift diffuse necking model
description: Considere-based diffuse necking criterion applied to biaxial loading to predict limit strains with a Ludwik-Hollomon hardening law.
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

Considere-based diffuse necking criterion applied to biaxial loading to predict limit strains with a Ludwik-Hollomon hardening law.

# Key facts

- Considere's criterion: for a material with Ludwik-Hollomon hardening, necking starts when the true strain equals the hardening exponent n.[^R0407]
- Diffuse necking begins where the traction force is maximum, i.e. dF = 0, giving the condition dsigma/de = sigma.[^R0407]

# Equations

- $\frac{d\sigma}{d\varepsilon}=1+\sigma$ — Condition for plastic instability in uniaxial tension in terms of stress sigma and strain epsilon, equivalent to dF=0 for the traction force[^R0407]
- $\sigma=k\varepsilon^{n}$ — Ludwik-Hollomon hardening law: sigma flow stress, k strength coefficient, epsilon true strain, n hardening exponent[^R0407]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [hill localized necking model](/formability_failure/hill-localized-necking-model.md)
- [modified maximum force criterion](/formability_failure/modified-maximum-force-criterion.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 224
