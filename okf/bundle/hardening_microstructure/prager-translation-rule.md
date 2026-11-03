---
type: Equation
title: Prager translation rule
description: Associative kinematic hardening rule in which the backstress rate is proportional to the plastic flow direction, used to translate the yield surface.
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

Associative kinematic hardening rule in which the backstress rate is proportional to the plastic flow direction, used to translate the yield surface.

# Key facts

- The backstress rate follows the associative Prager rule so that the translation direction is aligned with the plastic flow direction.[^R0102]
- In the Prager formulation a closest point projection algorithm reduces to solving a single nonlinear scalar equation without restriction.[^R0102]

# Equations

- $\dot{\alpha}_1 = \frac{2}{3}H\dot{\varepsilon}^p$ — Backstress rate as a fraction of the effective hardening modulus times plastic strain rate; alpha is the backstress, H the effective hardening modulus, and epsilon^p the plastic strain rate (in the source the relation is written in terms of the multiplier and flow direction n).[^R0102]

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [multilinear kinematic hardening model](/hardening_microstructure/multilinear-kinematic-hardening-model.md)
- [effective hardening modulus](/hardening_microstructure/effective-hardening-modulus.md)

[^R0102]: Capturing yield surface evolution with a multilinear anisotropic kinematic hardening model (2016), p. 1, 2
