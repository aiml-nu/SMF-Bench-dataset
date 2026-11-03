---
type: Property
title: through-thickness strain rate in rolling
description: Strain rate in the strip thickness direction in the roll gap under homogeneous deformation and sticking friction; highest at roll inlet and zero at exit.
tags: []
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Strain rate in the strip thickness direction in the roll gap under homogeneous deformation and sticking friction; highest at roll inlet and zero at exit.

# Key facts

- With sticking friction and homogeneous deformation, the through-thickness strain rate is highest at the roll inlet and zero at the exit.[^R0317]
- The mean through-thickness strain rate in the roll gap equals vR sin(alpha_D)/h0; in an example with vR = 2.29 m/s and h0 = 5.2 mm it was about 28 1/s.[^R0317]

# Equations

- $\dot{\varepsilon} = \frac{2 v_R \sin\alpha}{h_1 + 2R(1-\cos\alpha)}$ — Thickness strain rate at roll angle alpha, with roll surface speed vR, roll radius R, exit thickness h1.[^R0317]

# Related concepts

- [flat rolling](/plasticity/flat-rolling.md)
- [sticking friction](/tribology/sticking-friction.md)
- [effective strain rate](/rate_temperature/effective-strain-rate.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 381, 382, 383
