---
type: Property
title: layer thickness
description: Individual layer thickness in an AEB laminate that halves each iteration and becomes inconsistent at high layer counts.
tags: []
sources:
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Individual layer thickness in an AEB laminate that halves each iteration and becomes inconsistent at high layer counts.

# Key facts

- Expected layer thickness halves each iteration: 794 µm for 2 layers, 396 µm for 4 layers and 198 µm for 8 layers in a tube with constant wall thickness.[^R0550]
- At 8 layers the layer thickness varied greatly; some layers thinned to nearly zero, indicating inconsistency at fine layering.[^R0550]

# Equations

- $t_{layer,i} \propto 2^{-i}$ — Layer thickness after iteration i decreases exponentially with iteration count (layer count doubles each iteration).[^R0550]

# Related concepts

- [accumulative extrusion bonding](/tooling_equipment/accumulative-extrusion-bonding.md)
- [expansion](/springback_residual/expansion.md)

[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 145, 146, 148
