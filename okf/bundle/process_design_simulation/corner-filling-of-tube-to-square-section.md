---
type: Operation
title: corner filling of tube to square section
description: Hydroforming a circular tube into a square die by internal pressure; the corner radius shrinks as the wall fills the corner, and friction and sliding/sticking control the tension distribution.
tags: []
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hydroforming a circular tube into a square die by internal pressure; the corner radius shrinks as the wall fills the corner, and friction and sliding/sticking control the tension distribution.

# Key facts

- When the tube is hydroformed into a square die, the corner radius decreases as the contact length grows, with dr = -dl.[^R0412]
- Tension in the unsupported corner increases as the corner radius decreases, and friction makes the tension vary linearly with arc length along the sliding zone with slope mu p.[^R0412]
- A sticking zone forms where strain is insufficient to stretch the wall, while sliding occurs in the unsupported corner; the transition thickness t_s is the critical point.[^R0412]

# Equations

- $\frac{d T_\theta}{ds} = \mu p$ — Change of hoop tension along the die wall in the sliding zone, with mu the friction coefficient, p the pressure and s the arc length.[^R0412]

# Related concepts

- [hydroforming](/tooling_equipment/hydroforming.md)
- [friction coefficient](/tribology/friction-coefficient.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 269, 270, 271
