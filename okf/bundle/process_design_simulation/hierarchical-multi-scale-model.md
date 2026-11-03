---
type: Model
title: hierarchical multi-scale model
description: Simulation framework coupling crystal plasticity virtual experiments with macroscopic finite element forming simulations, updating the yield locus as texture evolves.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Simulation framework coupling crystal plasticity virtual experiments with macroscopic finite element forming simulations, updating the yield locus as texture evolves.

# Key facts

- The hierarchical model re-identified the yield criterion adaptively as the texture evolved in cup drawing, using the crystal plasticity model to supply calibration data.[^R0407]
- A hierarchical multi-scale cup drawing simulation for the AA6016-T4 example took about 5 hours on ten 12-core nodes, versus 1 hour on one node for conventional simulations.[^R0407]
- The virtual experiment texture input can be measured by X-ray diffraction and consumes approximately 1 of material, requiring a single experiment.[^R0407]

# Related concepts

- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [BBC2008 yield criterion](/plasticity/bbc2008-yield-criterion.md)
- [texture evolution](/hardening_microstructure/texture-evolution.md)
- [cup drawing test](/testing_characterisation/cup-drawing-test.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 113, 115, 117
