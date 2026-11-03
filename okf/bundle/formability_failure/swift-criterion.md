---
type: Model
title: swift criterion
description: Biaxial extension of Considere's criterion assuming simultaneous maxima of both load components, giving a diffuse necking limit; known to be conservative.
tags: []
sources:
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Biaxial extension of Considere's criterion assuming simultaneous maxima of both load components, giving a diffuse necking limit; known to be conservative.

# Key facts

- Swift's criterion assumes diffuse necking occurs when both principal load components reach their maxima simultaneously; this assumption is rarely observed experimentally.[^R0337]
- The Swift criterion consistently underestimates experimental FLDs and gives very conservative predictions, being activated earlier than Hora's criterion for expansion.[^R0337]
- For Hollomon hardening with n = 0.18, the Swift criterion gives plane strain limit strain equal to n.[^R0337]

# Equations

- $\frac{d\sigma}{\sigma d\varepsilon}=\frac{(\partial\sigma/\partial\sigma_1)^2\sigma_1+(\partial\sigma/\partial\sigma_2)^2\sigma_2}{(\partial\sigma/\partial\sigma_1)\sigma_1+(\partial\sigma/\partial\sigma_2)\sigma_2}$ — Swift maximum force criterion: ratio of equivalent stress hardening rate to stress, expressed through yield function derivatives with respect to principal stresses sigma1 and sigma2.[^R0337]

# Related concepts

- [considere criterion](/formability_failure/considere-criterion.md)
- [diffuse necking](/formability_failure/diffuse-necking.md)
- [maximum force criterion](/formability_failure/maximum-force-criterion.md)

[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 7, 10
