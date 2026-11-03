---
type: Model
title: plastic zone
description: Region of the workpiece undergoing plastic deformation at a given time step; it may be local (rolling) or spread through the workpiece (closed-die forging).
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

Region of the workpiece undergoing plastic deformation at a given time step; it may be local (rolling) or spread through the workpiece (closed-die forging).

# Key facts

- In rolling the plastic zone is only the material in the roll gap at the current step and moves through the workpiece as forming proceeds.[^R0317]
- In closed-die forging the plastic zone extends through the whole workpiece from the start until the flash emerges at the final stage.[^R0317]

# Related concepts

- [flat rolling](/plasticity/flat-rolling.md)
- [closed-die forging](/process_design_simulation/closed-die-forging.md)
- [flow stress](/plasticity/flow-stress.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 24
