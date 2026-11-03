---
type: Property
title: increment step size
description: The vertical step down per tool pass (delta z) in incremental forming, which controls surface quality, forces and formability.
tags: []
sources:
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The vertical step down per tool pass (delta z) in incremental forming, which controls surface quality, forces and formability.

# Key facts

- Large vertical increment steps give higher surface roughness and can cause an orange peel effect.[^R0492]
- Increasing the vertical step size increases forming forces, but its effect is much smaller than that of draw angle and tool size.[^R0492]
- The orange peel effect is also influenced by the horizontal step sizes and the draw angle.[^R0492]

# Equations

- $\Delta z$ — incremental step size: vertical depth decrement of the tool between successive contour passes[^R0492]

# Related concepts

- [formability](/formability_failure/formability.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [forming force](/process_design_simulation/forming-force.md)
- [orange peel](/quality_defects/orange-peel.md)

[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 24
