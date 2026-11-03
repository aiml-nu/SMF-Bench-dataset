---
type: Model
title: hill localized necking model
description: Hill's analytical localized necking model predicts a forming limit line where the major and minor strains sum to the hardening exponent n.
tags:
- hill model
- localized necking
- fld
- hardening exponent
- zero extension
- limit strain
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hill's localized necking model is an analytical model that assumes the neck develops along a zero-extension direction. It gives a limit line in strain space where the sum of the major and minor strains equals the hardening coefficient n. The model therefore predicts the left-side limit depending only on n.

# Key facts
- In Hill's model the FLC depends only on the hardening coefficient, not on the yield criterion, because e1+e2 = n [^R0407][^R0412].
- The predicted limit depends only on n and not on the yield function, since the strain sum satisfies epsilon1 plus epsilon2 equals n [^R0412].
- Localized necking is inhibited for biaxial elongation strain paths because zero-extension planes do not exist [^R0407].

# Equations
- $\varepsilon_1+\varepsilon_2=n$, the Hill localized necking limit line, where $\varepsilon_1$ and $\varepsilon_2$ are the major and minor strains and $n$ is the hardening exponent [^R0407].
- $\varepsilon_1^*+\varepsilon_2^*=n$, where $\varepsilon_1^*$ and $\varepsilon_2^*$ are the major and minor limit strains in the Hill model [^R0412].

# Related concepts

- [swift diffuse necking model](/formability_failure/swift-diffuse-necking-model.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 228, 231
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 176, 177
