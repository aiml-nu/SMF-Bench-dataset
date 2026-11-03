---
type: Equipment
title: thin shell element
description: Shell elements that include bending through extra rotation parameters at nodes; solid-element approximations of thin shells suffer locking.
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

Shell elements that include bending through extra rotation parameters at nodes; solid-element approximations of thin shells suffer locking.

# Key facts

- A shell element can include membrane velocity plus two rotation parameters at each node accounting for local rotation of the normal vector.[^R0582]
- Bending effects in thin shells may be included with thin three-dimensional solid elements, but this tends to overconstrain bending and gives inaccurate results.[^R0582]

# Related concepts

- [locking](/process_design_simulation/locking.md)
- [membrane element](/process_design_simulation/membrane-element.md)
- [reduced integration](/process_design_simulation/reduced-integration.md)

[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 15, 16
