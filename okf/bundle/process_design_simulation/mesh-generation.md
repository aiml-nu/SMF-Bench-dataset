---
type: Operation
title: mesh generation
description: Creating the finite element mesh for a forming simulation; structured and dichotomic/Delaunay methods are the main approaches, with remeshing needed for incremental forming simulations.
tags: []
sources:
- id: R0577
  resource: /references/R0577.md
  title: 'Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Creating the finite element mesh for a forming simulation; structured and dichotomic/Delaunay methods are the main approaches, with remeshing needed for incremental forming simulations.

# Key facts

- Structured meshing divides the domain into simple subdomains, meshes each separately and assembles them; it is still widely used in 3D codes but is hard to automate and can give low-quality meshes at subdomain connections.[^R0577]
- Dichotomic meshing repeatedly splits the domain into two subdomains until only triangles or tetrahedra remain, and avoids the limitations of structured meshing.[^R0577]
- Manual mesh generation for complex forming geometries is almost impossible, which drove the development of automatic meshing and remeshing tools.[^R0577]

# Related concepts

- [remeshing](/process_design_simulation/remeshing.md)
- [delaunay triangulation](/process_design_simulation/delaunay-triangulation.md)
- [mesh quality](/process_design_simulation/mesh-quality.md)

[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 1, 2
