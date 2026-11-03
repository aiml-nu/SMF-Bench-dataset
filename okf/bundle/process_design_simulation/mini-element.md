---
type: Equipment
title: mini-element
description: The mini element is a stable mixed finite element that enriches linear velocity with a centroid bubble function and pairs it with linear pressure, allowing bubble degrees of freedom to be eliminated at element level.
tags:
- finite element
- mini element
- incompressible flow
- bubble function
- mixed formulation
- sheet metal forming
sources:
- id: R0551
  resource: /references/R0551.md
  title: 'Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0582
  resource: /references/R0582.md
  title: 'Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The mini element is a mixed finite element for incompressible or near-incompressible flow, built on a triangle or tetrahedron. It combines linear triangular velocity enriched with a centroid bubble function and linear pressure. The internal bubble node can be eliminated at element level, which keeps the formulation stable and reduces the global number of unknowns.[^R0551][^R0582]

# Key facts
- The mini element adds one bubble velocity shape function per element and uses linear pressure.[^R0551]
- The bubble degrees of freedom are condensed out at element level.[^R0551][^R0582]
- In two dimensions the bubble shape function equals 1 at the centroid, is zero on the element boundary, and is linear in each subtriangle.[^R0582]
- Because the bubble function vanishes on the boundary, its internal degree of freedom can usually be eliminated at element level, reducing the global number of unknowns.[^R0582]
- The mini element is becoming popular because it is reliable and cost effective for incompressible flow.[^R0551]

# Practical guidance
- Use the mini element for incompressible or near-incompressible material flow, where the internal centroid node can be eliminated at element level.[^R0551][^R0582]

# Related concepts

- [incompressibility](/process_design_simulation/incompressibility.md)
- [lagrange multiplier method](/process_design_simulation/lagrange-multiplier-method.md)
- [three-node triangular element](/process_design_simulation/three-node-triangular-element.md)
- [bubble element](/process_design_simulation/bubble-element.md)

[^R0551]: Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 11, 12
[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 3
