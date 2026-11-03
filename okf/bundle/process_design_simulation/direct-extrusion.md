---
type: Process
title: direct extrusion
description: Direct extrusion pushes a billet through a die in the same direction as ram travel, with container-wall friction increasing ram force and producing a thick peripheral layer.
tags:
- extrusion
- direct extrusion
- friction
- ram force
- billet
- container wall
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
In direct extrusion the billet is pushed by a ram through a die in the same direction as ram motion. The billet moves relative to the container wall, which creates sticking-friction shear zones. The resulting deformation leaves a thicker peripheral surface layer and a scraping effect at the rear end.[^R0317][^R0403]

# Key facts

### Friction and force
- Friction between billet and container wall requires greater ram force in direct extrusion.[^R0403]
- Direct extrusion equipment is simpler and less costly than indirect extrusion equipment.[^R0403]

### Peripheral layer and rear-end scraping
- The ram scrapes the retained peripheral billet layer inward at the rear end, strongly predeforming that region before it enters the primary deformation zone.[^R0317]
- The peripheral surface layer of the rod is much thicker than in indirect extrusion, and it grows roughly linearly along the rod length.[^R0317]
- Backward (indirect) extrusion shows a stronger tendency for the peripheral billet layer to flow into the rod than forward extrusion.[^R0317]

# Equations
- Ram pressure for direct extrusion: $p_{d.e} = Y_f\left(\varepsilon_x + \frac{2L}{D_o}\right)$[^R0403]
  - $p_{d.e}$: ram pressure for direct extrusion
  - $Y_f$: flow stress
  - $\varepsilon_x$: extrusion strain
  - $L$: billet length
  - $D_o$: billet diameter

# Practical guidance
- Direct extrusion is the simpler and less costly option in equipment terms, but the container-wall friction it introduces requires greater ram force.[^R0403]

# Related concepts

- [backward extrusion](/process_design_simulation/indirect-extrusion.md)
- [shear zone in extrusion](/plasticity/shear-zone-in-extrusion.md)
- [emptying diagram](/process_design_simulation/emptying-diagram.md)
- [extrusion ratio](/plasticity/extrusion-ratio.md)
- [friction](/tribology/friction.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 205, 206, 208, 210
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 124, 139
