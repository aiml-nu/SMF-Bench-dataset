---
type: Equipment
title: four-node quadrilateral element
description: Bilinear isoparametric quadrilateral mapping the square [-1,1]^2 onto convex quadrilaterals; popular for incompressible flow with reduced integration but hard to remesh well.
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

Bilinear isoparametric quadrilateral mapping the square [-1,1]^2 onto convex quadrilaterals; popular for incompressible flow with reduced integration but hard to remesh well.

# Key facts

- The bilinear quadrilateral is often used with four Gauss points, and for incompressible flow with reduced integration using one Gauss point for the penalty term.[^R0582]
- Quadrilateral meshes are harder than triangle meshes to generate automatically for complex domains without producing distorted elements.[^R0582]

# Related concepts

- [reduced integration](/process_design_simulation/reduced-integration.md)
- [remeshing](/process_design_simulation/remeshing.md)
- [incompressibility](/process_design_simulation/incompressibility.md)

[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 7
