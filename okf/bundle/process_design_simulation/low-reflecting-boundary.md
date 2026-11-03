---
type: Practice
title: low-reflecting boundary
description: Boundary that lets waves leave the model without reflection in time-dependent or frequency analyses.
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

Boundary that lets waves leave the model without reflection in time-dependent or frequency analyses.

# Key facts

- The default mechanical impedance is 0.5 times density times the sum of pressure and shear wave speeds, taken from domain material data.[^R0077]
- The low-reflecting boundary can be sensitive to the direction of the incoming wave.[^R0077]

# Equations

- $d_i = 0.5 \rho (c_p + c_s)$ — Default mechanical impedance; rho density, c_p pressure wave speed, c_s shear wave speed[^R0077]

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 548
