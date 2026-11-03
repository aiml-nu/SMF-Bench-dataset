---
type: Defect
title: fatigue wear
description: Fatigue wear is surface damage at a tool or die and workpiece interface caused by cyclic loading, which cracks the surface and removes material by spalling or pitting.
tags:
- fatigue wear
- tribology
- cyclic loading
- spalling
- pitting
- ratcheting
sources:
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Fatigue wear is wear that results from cyclic loading at the interface between a tool or die and the workpiece. Cracks form and coalesce, removing material by spalling or pitting. Ratcheting in rails is a key case of this wear mode. [^R0490][^R0023]

# Key facts
### Mechanism
- Cyclic loading at the tool or die and workpiece interface causes cracks that coalesce and remove material by spalling or pitting. [^R0490]
- In the ratcheting mode, plastic deformation accumulates until ductility is exceeded, causing rail rupture. [^R0023]

### Role of lubrication
- Lubricant reduces friction and the stresses that cause fatigue. [^R0490]
- If a crack forms, lubricant trapped in the crack under cyclic loading can generate high hydrostatic pressure that propagates the crack. [^R0490]
- Pitting does not normally occur in unlubricated interfaces unless chemical attack takes place. [^R0490]

### Modelling
- Multiaxial critical plane criteria such as Smith-Watson-Topper and Morrow may overestimate fatigue life or lack prediction stability. [^R0023]

# Equations
- $N_f = \varepsilon_C / \Delta \varepsilon_r$ gives the number of cycles to failure by ratcheting, where $N_f$ is the number of cycles to failure, $\varepsilon_C$ is the critical strain for failure, and $\Delta \varepsilon_r$ is the equivalent ratcheting plastic strain per cycle. [^R0023]

# Practical guidance
- Use lubricant to reduce friction and the stresses that cause fatigue at the tool-workpiece interface. [^R0490]

# Related concepts

- [fretting wear](/quality_defects/fretting-wear.md)
- [rolling contact fatigue](/quality_defects/rolling-contact-fatigue.md)
- [wear](/tribology/wear.md)
- [lubrication](/tribology/lubrication.md)

[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 7
[^R0490]: Roll Forming Handbook (2005), p. 193
