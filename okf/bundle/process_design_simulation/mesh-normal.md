---
type: Model
title: mesh normal
description: Contact normal derived from adjacent FE mesh nodes rather than the tool surface, giving consistent equilibrium in membrane contact.
tags: []
sources:
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Contact normal derived from adjacent FE mesh nodes rather than the tool surface, giving consistent equilibrium in membrane contact.

# Key facts

- In the mesh normal approach, the contact normal is computed from connected FEM nodes, so its derivatives appear across the stiffness matrix and not only on the diagonal.[^R0578]
- For frictionless membrane contact, a tool-normal description gives different stresses on the two sides of a contact node, while the mesh normal yields a physically uniform strain state.[^R0578]
- Mesh normal and tool normal computation times were within about 10 percent of each other despite the wider stiffness bandwidth of the mesh normal.[^R0578]

# Equations

- $n_k = \frac{N_i + N_j}{|N_i + N_j|}$ — Two-dimensional nodal unit normal as the normalized sum of the unit normals of the two adjacent line elements.[^R0578]

# Related concepts

- [contact algorithm](/process_design_simulation/contact-algorithm.md)
- [tool normal](/process_design_simulation/tool-normal.md)
- [friction](/tribology/friction.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 12, 13, 17
