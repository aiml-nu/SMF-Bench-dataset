---
type: Model
title: elliptic cap
description: Elliptic yield surface added on the compressive side of soil models to limit the admissible hydrostatic pressure.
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

Elliptic yield surface added on the compressive side of soil models to limit the admissible hydrostatic pressure.

# Key facts

- The initial pressure pa is where the elastic range of a Mohr-Coulomb pyramid or Drucker-Prager cone stops being valid; the limit pressure pb is the maximum admissible hydrostatic pressure for plastic deformation.[^R0077]
- With isotropic hardening, the limit pressure pb increases from its initial value as volumetric plastic strain accumulates in compression, and the ellipse grows and shifts.[^R0077]

# Equations

- $\frac{(p-p_a)^2}{(p_b-p_a)^2}+\left(\frac{q}{q_a}\right)^2=1$ — Elliptic cap in p-q space, with p hydrostatic pressure (positive in compression), q equivalent deviatoric stress, pa and pb pressure intercepts, qa the q value at the cap-cone intersection[^R0077]
- $p_b = p_{b0}\left(1+\frac{K_{iso}}{...}\right)$ — Hardening of limit pressure, with pb0 initial limit pressure, Kiso isotropic hardening modulus, volumetric plastic strain and its maximum[^R0077]

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 293, 294, 295
