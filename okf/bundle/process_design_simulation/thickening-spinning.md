---
type: Operation
title: thickening spinning
description: Incremental radial compression of a disc rim by rollers on a rotating blank, done in multiple steps when the total thickening ratio is large.
tags: []
sources:
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Incremental radial compression of a disc rim by rollers on a rotating blank, done in multiple steps when the total thickening ratio is large.

# Key facts

- For low carbon steel the recommended thickening ratio per single spinning step is at most 1.4; larger total thickening requires a multi-step process.[^R0406]
- The number of forming steps follows from the total thickening ratio, with equal average strain per step so each step ratio is the Nth root of the total ratio.[^R0406]
- In a 1045 steel rim thickening example, a total ratio of 3.33 needed four steps, with feed of 0.05 mm per revolution and roller clamping force of 500 kN on a 1000 kN machine.[^R0406]
- Roller groove surfaces were heat-treated to HRC 58-62 and polished to 0.4 um, and graphite emulsion was used for lubrication and cooling.[^R0406]

# Equations

- $\lambda_n = t_{n-1}/t_n$ — Thickening ratio of step n; t_{n-1} is rim thickness before step n, t_n is thickness after step n.[^R0406]
- $\lambda = t_N/t_0$ — Total thickening ratio; t_N is target thickness and t_0 is initial thickness.[^R0406]
- $t_n = t_0^{(N-n)/N}\,t_N^{\,n/N}$ — Rim thickness after step n in a multi-step process with equal strain per step; N is total number of steps and n the step index.[^R0406]

# Related concepts

- [radial feeding force](/process_design_simulation/radial-feeding-force.md)

[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 59, 62, 64
