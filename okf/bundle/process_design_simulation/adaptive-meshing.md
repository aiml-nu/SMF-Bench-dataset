---
type: Operation
title: adaptive meshing
description: Mesh refinement technique that refines elements where deformation is concentrated and coarsens elsewhere, keeping accuracy at lower cost.
tags: []
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Mesh refinement technique that refines elements where deformation is concentrated and coarsens elsewhere, keeping accuracy at lower cost.

# Key facts

- Adaptive meshing refines elements based on angle change or thickness change indicators; the angle indicator refines when the angle between shell elements exceeds a user value, and the thickness indicator refines when blank thickness reaches a user value.[^R0405]
- In incremental forming, large deformation concentrates near the tool, so coarse elements there are refined while the rest stays coarse.[^R0405]

# Related concepts

- [finite element analysis of incremental sheet forming](/process_design_simulation/finite-element-analysis-of-incremental-sheet-forming.md)
- [mesh size](/process_design_simulation/mesh-size.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 153, 154
