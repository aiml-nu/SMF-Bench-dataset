---
type: Model
title: membrane analysis
description: Analytical shell approach that neglects bending moments and solves equilibrium of the thin sheet in the small plastic zone under the tool, used here to build a closed-form SPIF model.
tags: []
sources:
- id: R0445
  resource: /references/R0445.md
  title: Revisiting the fundamentals of single point incremental forming by means of membrane analysis
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Analytical shell approach that neglects bending moments and solves equilibrium of the thin sheet in the small plastic zone under the tool, used here to build a closed-form SPIF model.

# Key facts

- The membrane analysis neglects bending moments and treats circumferential, meridional and thickness stresses as principal stresses, assuming axial symmetry.[^R0445]
- The model assumes rigid-perfectly plastic, isotropic material with no strain hardening or anisotropy.[^R0445]
- Friction is decomposed into a meridional component from tool step down and a circumferential component from tool rotation, and the circumferential friction effect can be neglected in the analysis.[^R0445]

# Related concepts

- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [plane strain](/plasticity/plane-strain.md)
- [tool-sheet friction](/tribology/tool-sheet-friction.md)

[^R0445]: Revisiting the fundamentals of single point incremental forming by means of membrane analysis (2008), p. 4, 5, 11
