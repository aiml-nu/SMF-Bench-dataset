---
type: Defect
title: locking
description: Numerical stiffness artifact in finite elements where the element is too stiff in some deformation modes, typically incompressibility or thin bending, giving inaccurate results.
tags: []
sources:
- id: R0582
  resource: /references/R0582.md
  title: 'Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical stiffness artifact in finite elements where the element is too stiff in some deformation modes, typically incompressibility or thin bending, giving inaccurate results.

# Key facts

- An element that is too stiff in some deformation modes produces locking, particularly when incompressibility constraints are imposed.[^R0582]
- In thin-shell solid elements, too much constraint is imposed when element thickness is small relative to other dimensions, causing bending to be nearly prevented for numerical reasons; a remedy is reduced integration of the bending terms.[^R0582]

# Related concepts

- [incompressibility](/process_design_simulation/incompressibility.md)
- [reduced integration](/process_design_simulation/reduced-integration.md)
- [hourglass](/process_design_simulation/hourglass.md)
- [thin shell element](/process_design_simulation/thin-shell-element.md)

[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 1, 15, 16
