---
type: Model
title: workpiece displacement model
description: Analytical estimate of tube motion under magnetic pressure based on Newton's second law, with the workpiece accelerated by the magnetic force.
tags: []
sources:
- id: R0432
  resource: /references/R0432.md
  title: 'Electromagnetic forming: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Analytical estimate of tube motion under magnetic pressure based on Newton's second law, with the workpiece accelerated by the magnetic force.

# Key facts

- The minimum magnetic field strength for electromagnetic compression of tubes depends only on wall thickness, outer radius and flow stress, under the assumption of a fully shielded field and Tresca yield criterion.[^R0432]
- A coupled finite element analysis is needed to capture the influence of workpiece deformation on the inductance and the acting magnetic pressure.[^R0432]

# Equations

- $u = \frac{B_m^2}{4\mu_0\sigma_s} t^2$ — Workpiece displacement u after time t under a magnetic flux density Bm, with mu0 the permeability of free space and sigma_s the workpiece density (in the source notation).[^R0432]
- $H_{min} \approx \sqrt{-\frac{2}{\mu_0} k_f \ln\left(1-\frac{s}{r_o}\right)}$ — Approximate minimum magnetic field strength for tube compression: k_f flow stress, s wall thickness, r_o outer radius, mu0 permeability.[^R0432]

# Related concepts

- [magnetic pressure](/plasticity/magnetic-pressure.md)
- [flow stress](/plasticity/flow-stress.md)
- [electromagnetic forming](/tooling_equipment/electromagnetic-forming.md)

[^R0432]: Electromagnetic forming: A review (2011), p. 11
