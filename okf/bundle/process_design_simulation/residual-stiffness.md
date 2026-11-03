---
type: Property
title: residual stiffness
description: Small numerical stiffness k added to fully damaged regions to keep the stiffness matrix non-singular; too large values bias toughness.
tags: []
sources:
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Small numerical stiffness k added to fully damaged regions to keep the stiffness matrix non-singular; too large values bias toughness.

# Key facts

- A residual stiffness of 1e-3 raises the energy release rate needed for crack growth by over 20%, so it is too large.[^R0113]
- A residual stiffness of about 1e-5 keeps the computed J-integral within 1% of Gc while maintaining numerical stability.[^R0113]

# Related concepts

- [phase field damage model](/formability_failure/phase-field-damage-model.md)
- [J-integral](/formability_failure/j-integral.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 56
