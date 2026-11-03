---
type: Model
title: analytical springback model
description: Closed-form model that predicts springback of a plane-strain bent sheet from the moment-curvature balance with a neutral fiber shift and Swift hardening.
tags: []
sources:
- id: R0087
  resource: /references/R0087.md
  title: A One-step Analytical Approach for Springback Compensation in Channel Forming Process
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Closed-form model that predicts springback of a plane-strain bent sheet from the moment-curvature balance with a neutral fiber shift and Swift hardening.

# Key facts

- The model assumes plane strain, planes normal to the sheet stay planar, volume conservation (radial plus tangential strain equal zero), Swift hardening law and Hill's 48 quadratic yield criterion for normally anisotropic sheet.[^R0087]
- The neutral fiber position shifts continuously during forming, and the bending radius after springback is found from the bending moment and the elastic modulus.[^R0087]
- Analytical springback prediction agreed with FE results with a normalized RMS error of 2.3 percent for the channel case.[^R0087]

# Equations

- $\sigma = K(\varepsilon_0+\varepsilon)^n$ — Swift hardening law: flow stress sigma as function of effective strain, hardening coefficient K, pre-strain eps0, hardening exponent n[^R0087]
- $\frac{1}{r'_c}-\frac{1}{r_c}=\frac{12M_c(1-\nu^2)}{Ebt^3}$ — Change in curvature from springback: r_c initial bend radius, r'_c radius after springback, M bending moment, E Young's modulus, nu Poisson ratio, b sheet width, t sheet thickness[^R0087]
- $F=\frac{2R+1}{R+1}$ — Plane-strain anisotropy coefficient from transverse anisotropy coefficient R[^R0087]

# Related concepts

- [springback](/springback_residual/springback.md)
- [hill yield criterion](/plasticity/hill-yield-criterion.md)
- [swift hardening law](/hardening_microstructure/swift-hardening-law.md)
- [neutral fiber](/springback_residual/neutral-fiber.md)

[^R0087]: A One-step Analytical Approach for Springback Compensation in Channel Forming Process (2009), p. 2, 3, 4, 5
