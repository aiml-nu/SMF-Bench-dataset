---
type: Property
title: backpull
description: Tension in the wire in front of the die, reduced between drawing cells by capstan slip.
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

Tension in the wire in front of the die, reduced between drawing cells by capstan slip.

# Key facts

- Drawing is stable only if the tension behind the die, F0 plus F, stays below the breaking force, which is the tensile strength times the original wire area.[^R0317]
- Running the capstans slightly faster than the wire creates slip, which lowers the wire tension between drawing steps.[^R0317]

# Equations

- $F_1 = F_0 + F < F_f = R_m A_0$ — Outlet tension equals backpull plus drawing force and must stay below the breaking force; R_m is tensile strength and A_0 initial area[^R0317]

# Related concepts

- [drawing force](/process_design_simulation/drawing-force.md)
- [wiredrawing](/plasticity/wiredrawing.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 399
