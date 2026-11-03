---
type: Phenomenon
title: neutral layer
description: The neutral layer is the layer within a bent sheet that keeps its length, lying between the compressed inner zone and the stretched outer zone.
tags:
- sheet metal
- bending
- neutral layer
- flat pattern
- bend allowance
sources:
- id: R0395
  resource: /references/R0395.md
  title: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The neutral layer is the layer of sheet material within a bend that is neither stretched nor compressed. It lies between the compressed inner side and the stretched outer side of the bend. It is used to map flat patterns to bent shapes.

# Key facts
- During bending, the inner side of the sheet is compressed and the outer side is stretched. [^R0395]
- A constant-length layer lies between the compressed and stretched sides; this is called the neutral layer. [^R0395]
- The neutral layer is neither stretched nor compressed during bending. [^R0402]
- The neutral layer factor controls the geometric mapping between folded, unfolded and partially bent states. [^R0402]

# Practical guidance
- The neutral layer factor is the parameter used to map between folded, unfolded and partially bent geometry. [^R0402]

# Related concepts

- [springback](/springback_residual/springback.md)
- [u bending](/plasticity/u-bending.md)
- [bending](/plasticity/bending.md)

[^R0395]: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation (2016), p. 2
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 18, 21
