---
type: Model
title: thomason plastic limit-load model
description: Micromechanical model of internal necking between voids that predicts coalescence from void geometry and stress triaxiality, without fitting.
tags: []
sources:
- id: R0058
  resource: /references/R0058.md
  title: Numerical analysis of failure in sheet metal forming with experimental validation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Micromechanical model of internal necking between voids that predicts coalescence from void geometry and stress triaxiality, without fitting.

# Key facts

- In Thomason's model void coalescence depends not only on void volume fraction but also on void-matrix geometry and stress triaxiality, and failure initiation needs no prior fitting of the coalescence point.[^R0058]
- Thomason's original empirical constraint relation used constants F=0.1, G=1.2, N=2, M=0.5 for an isotropic non-hardening material, and the original model was derived for triaxiality 0.5 to 3, above the 0.33 to 1.0 range typical of sheet forming.[^R0058]
- Zhang and Niemi's modification uses the mean void radius; it greatly reduces predictions at low stress triaxiality while leaving high-triaxiality predictions almost unchanged.[^R0058]

# Equations

- $\frac{\sigma_n}{\sigma_Y} \approx \left[\frac{F}{\sqrt{\ldots}}\right]... $ — Thomason plastic constraint factor relating mean stress to matrix yield stress; empirical fit with constants F, G, exponents N, M and void geometry ratio (exact form in source).[^R0058]

# Related concepts

- [void coalescence](/formability_failure/void-coalescence.md)
- [gurson model](/formability_failure/gurson-model.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)

[^R0058]: Numerical analysis of failure in sheet metal forming with experimental validation (2001), p. 3, 12, 13
