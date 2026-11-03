---
type: Model
title: duncan-selig model
description: Extension of the Duncan hyperbolic model with a nonlinear volumetric (bulk) response for soils, after Selig.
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

Extension of the Duncan hyperbolic model with a nonlinear volumetric (bulk) response for soils, after Selig.

# Key facts

- Selig extended the Duncan et al. model with a nonlinear volumetric response so that the bulk modulus depends on elastic volumetric strain.[^R0077]
- The volumetric strain asymptote epsilon_ult is the maximum volumetric compression, and K is the bulk modulus at zero strain.[^R0077]

# Equations

- $p=K\left(-\varepsilon_{el,vol}\right)\cdots\text{(pressure relation)}; K_s=\frac{K}{1-\varepsilon_{el,vol}/\varepsilon_{ult}}$ — Secant bulk modulus K_s reduces as volumetric compression approaches the asymptote epsilon_ult; K is initial bulk modulus.[^R0077]

# Related concepts

- [duncan-chang hyperbolic model](/plasticity/duncan-chang-hyperbolic-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 252
