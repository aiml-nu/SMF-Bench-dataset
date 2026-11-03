---
type: Defect
title: edge waviness
description: Edge waviness is a wavy strip edge in coils or roll-formed products, where the edges are longer than the centre and so become wavy.
tags:
- edge waviness
- roll forming
- coil
- edge strain
- roll deflection
- weld quality
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Edge waviness is a wavy shape along the strip or product edges, where the edges are longer than the centre. In roll forming, the strip edge travels a longer path than the centre, producing permanent edge strain. Wavy edges can also originate in thinner, longer coil edges produced during thickness reduction.[^R0491][^R0490]

# Key facts

### Causes
- Too high pressure on the edges elongates the material and produces wavy edges in the finished product.[^R0491]
- Wide flat elements with a large degree of bending generate higher edge stress and waviness, because the strip edge travels a longer path than the centre during roll forming.[^R0491]
- Edge waviness is caused either by wavy starting material or by excessive strain created during forming.[^R0491]
- Thinner and therefore longer edges of a coil cannot run away from the centre and form a wavy shape.[^R0490]
- Coils that are thinner at the edges than at the centre are the usual type produced by mills.[^R0490]
- A bent shaft, especially in cantilevered mills, can produce waviness.[^R0491]
- Excessive edge tension, incorrect flatteners, or misalignment can produce wavy edges on roll formed products.

### Effects
- Wavy edges mean the edges are longer than the centre, and this can yield a twisted product.[^R0491]
- Wavy edges reduce weld quality.[^R0491]
- Edges of deeper sections are wavier than shallow sections unless more passes and longer center distances are used.[^R0491]

### Dimensional relations
- With a bent shaft, the distance between maximum waviness is about three times the roll diameter.[^R0491]

# Equations
- $L_{\text{wave}} \approx 3D_{\text{roll}}$, where $L_{\text{wave}}$ is the distance between maximum waviness and $D_{\text{roll}}$ is the roll diameter (bent shaft case).[^R0491]

# Practical guidance
- Adding bend lines close to the edges reduces edge waviness.[^R0491]
- For deeper sections, use more passes and longer center distances to limit edge waviness.[^R0491]

# Related concepts

- [rolling crown](/tooling_equipment/rolling-crown.md)
- [centre waviness](/quality_defects/centre-waviness.md)
- [tension leveling](/tooling_equipment/tension-leveling.md)
- [twist](/springback_residual/twist.md)
- [flattener](/tooling_equipment/flattener.md)
- [camber](/quality_defects/camber.md)
- [oil canning](/quality_defects/oil-canning.md)
- [bend line](/tooling_equipment/bend-line.md)
- [stiffener rib](/process_design_simulation/stiffener-rib.md)
- [welding of roll formed sections](/process_design_simulation/welding-of-roll-formed-sections.md)

[^R0490]: Roll Forming Handbook (2005), p. 184, 185
[^R0491]: Roll Forming Handbook (2005), p. 66, 76, 77, 131
