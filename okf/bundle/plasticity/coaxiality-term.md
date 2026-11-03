---
type: Property
title: coaxiality term
description: Scalar that measures alignment between the structure tensor (or kinematic hardening) and the plastic flow direction; scales the flow resistance.
tags: []
sources:
- id: R0105
  resource: /references/R0105.md
  title: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Scalar that measures alignment between the structure tensor (or kinematic hardening) and the plastic flow direction; scales the flow resistance.

# Key facts

- In the model, the coaxiality scalar eta scales the isotropic hardening term in the flow rule so that resistance is larger when plastic flow continues in the same direction as prior flow.[^R0105]
- The anisotropic parameters C1 to C4 must sum to unity so that eta equals one when plastic flow is coaxial with the developed anisotropy.[^R0105]
- Setting eta to 1 in the study means anisotropy is assumed to occur only in the direction of plastic deformation, so an isotropic material loaded uniaxially shows no anisotropy in other directions.[^R0105]

# Equations

- $\eta(\bar\eta) = C_1\cos(\bar\eta)+C_2\cos(2\bar\eta)+C_3\cos(3\bar\eta)+C_4\cos(4\bar\eta)$ — Coaxiality scalar as a Fourier-type function of the angle eta-bar; C1..C4 are fitted anisotropic parameters.[^R0105]
- $\cos(\bar\eta) = \frac{a}{\|a\|}:\frac{d^p}{\|d^p\|}$ — Cosine of the angle between the structure tensor a and the plastic rate of deformation d^p.[^R0105]

# Related concepts

- [structure tensor](/hardening_microstructure/structure-tensor.md)
- [anisotropic plasticity flow rule](/plasticity/anisotropic-plasticity-flow-rule.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)

[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 8, 9, 10, 19
