---
type: Operation
title: inverse analysis
description: Method of finding a material flow curve by varying the flow stress input in an FEM model until simulated and measured load curves match.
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

Method of finding a material flow curve by varying the flow stress input in an FEM model until simulated and measured load curves match.

# Key facts

- In inverse analysis the flow stress input of the simulation is varied until simulated and experimental load-diameter data agree, giving a FEM-corrected flow curve.[^R0317]
- Inverse modeling can also determine the friction coefficient by matching simulated grid patterns to experimental ones in cylinder compression.[^R0317]

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)
- [flow stress](/plasticity/flow-stress.md)
- [bridgman correction](/testing_characterisation/bridgman-correction.md)
- [friction](/tribology/friction.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 258, 261
