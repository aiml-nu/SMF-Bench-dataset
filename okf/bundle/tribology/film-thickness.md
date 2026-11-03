---
type: Property
title: film thickness
description: Lubricant film thickness entrained between tool and workpiece depends on speed, viscosity, workpiece flow strength and tool geometry, and sets the lubrication regime.
tags: []
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Lubricant film thickness entrained between tool and workpiece depends on speed, viscosity, workpiece flow strength and tool geometry, and sets the lubrication regime.

# Key facts

- Entrained film thickness in the inlet zone increases with increasing speed or viscosity and decreases with increasing workpiece flow strength or tooling semi-angle.[^R0455]
- Within the work zone the film thickness decreases as workpiece surface velocity increases.[^R0455]
- Pressure-induced viscosity increase raises the film thickness and makes it insensitive to workpiece strength, while temperature rise lowers viscosity and entrained film thickness.[^R0455]

# Equations

- $h_1=\frac{3\mu V_1}{U_f\tan\theta}$ — Film thickness at inlet/work zone boundary for conical entry: h1 film thickness, mu viscosity, V1 inlet velocity, Uf workpiece flow strength, theta die semi-angle[^R0455]
- $h=h_1\frac{V_1}{V}$ — Film thickness in work zone: h thickness, h1 inlet thickness, V1 inlet velocity, V workpiece velocity[^R0455]

# Related concepts

- [lubrication regime](/tribology/lubrication-regime.md)
- [ironing](/plasticity/wall-ironing.md)
- [friction stress](/tribology/friction-stress.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 164, 165, 166
