---
type: Equation
title: extended Voce hardening law
description: Saturating hardening law for CRSS vs accumulated shear used in VPSC to describe strain hardening.
tags: []
sources:
- id: R0282
  resource: /references/R0282.md
  title: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Saturating hardening law for CRSS vs accumulated shear used in VPSC to describe strain hardening.

# Key facts

- Parameters tau0, theta0, tau1 and theta1 were fitted by matching the simulated uniaxial RD flow curve to experiment, giving the flow curve agreement shown for DX54.[^R0282]

# Equations

- $\tau=\tau_0+(\tau_1+\theta_1\gamma)\left(1-\exp\left(-\gamma\frac{\theta_0}{\tau_1}\right)\right)$ — CRSS tau as function of accumulated shear gamma; tau0 initial CRSS, tau0+tau1 back-extrapolated CRSS, theta0 initial hardening rate, theta1 asymptotic hardening rate.[^R0282]

# Related concepts

- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [self-hardening](/hardening_microstructure/self-hardening.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0282]: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change (2025), p. 3, 8
