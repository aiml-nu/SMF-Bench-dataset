---
type: Model
title: multilinear kinematic hardening model
description: Multilayer nested-surface model that discretises the uniaxial stress-strain curve, with outer surfaces acting only as hardening tools and the innermost von Mises surface as yield surface.
tags: []
sources:
- id: R0102
  resource: /references/R0102.md
  title: Capturing yield surface evolution with a multilinear anisotropic kinematic hardening model
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Multilayer nested-surface model that discretises the uniaxial stress-strain curve, with outer surfaces acting only as hardening tools and the innermost von Mises surface as yield surface.

# Key facts

- The outer surfaces are hardening surfaces, not yield surfaces; the actual yield surface is always the innermost one, and plastic strains are normal to it.[^R0102]
- The model reproduces the prescribed uniaxial stress-strain data exactly without parameter fitting, because the parameters are computed recursively from the discretised curve.[^R0102]
- Eliminating one inner hardening surface gives a less accurate hardening but does not change the overall anisotropy, flow or translation rule.[^R0102]

# Equations

- $\frac{1}{H_1}=\frac{1}{E^{ep}_{1}}-\frac{1}{E^{ep}_{0}}$ — Recursive form of the hardening modulus assigned to the first surface from the elastoplastic tangent moduli; the full recursion is given in the source as H_i in terms of successive tangent moduli E^ep and yield stresses.[^R0102]
- $$ — [^R0102]

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [Prager translation rule](/hardening_microstructure/prager-translation-rule.md)
- [effective hardening modulus](/hardening_microstructure/effective-hardening-modulus.md)

[^R0102]: Capturing yield surface evolution with a multilinear anisotropic kinematic hardening model (2016), p. 2, 4, 5, 6
