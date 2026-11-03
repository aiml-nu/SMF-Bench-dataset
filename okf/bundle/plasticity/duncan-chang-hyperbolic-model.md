---
type: Model
title: duncan-chang hyperbolic model
description: Hyperbolic nonlinear elastic model fitted to triaxial soil test data, giving a secant shear modulus that decreases with shear strain.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hyperbolic nonlinear elastic model fitted to triaxial soil test data, giving a secant shear modulus that decreases with shear strain.

# Key facts

- The Duncan-Chang model was originated by Kondner to fit undrained triaxial soil test data and was extended by Duncan and Chang.[^R0077]
- The stress-strain curve is described as a hyperbola in axial stress difference and axial strain, with parameter a related to initial Young's modulus (a = 1/E) and parameter b related to the asymptote qult, the ultimate deviatoric stress tied to soil strength.[^R0077]
- The secant shear modulus Gs decreases with shear strain, and at shear strain gamma_0.7 the secant shear modulus equals 0.7G.[^R0077]

# Equations

- $\frac{\sigma_1-\sigma_3}{\varepsilon}=a+b\varepsilon, \quad a=\frac{1}{E}, \quad b=\frac{1}{(\sigma_1-\sigma_3)_{ult}}=\frac{1}{q_{ult}}$ — Hyperbolic triaxial stress-strain fit; E is initial Young's modulus, q_ult is ultimate deviatoric stress, epsilon axial strain.[^R0077]
- $G_s=\frac{G}{1+\frac{3\gamma}{q_{ult}}}$ — Secant shear modulus; G initial shear modulus, gamma shear strain, q_ult ultimate deviatoric stress.[^R0077]

# Related concepts

- [secant modulus](/plasticity/secant-modulus.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 251, 252
