---
type: Operation
title: surface controlled overbending
description: Surface controlled overbending is a springback compensation method that fits parametric control surfaces to reference and springback shapes and transforms tools or CAD geometry through the resulting transformation surface.
tags:
- springback compensation
- overbending
- bezier surface
- b-spline
- tool compensation
- sheet metal forming
sources:
- id: R0091
  resource: /references/R0091.md
  title: The development of a finite elements based springback compensation tool for sheet metal products
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Surface controlled overbending (SCO) is a compensation method for springback. The reference and springback meshes are each approximated by parametric surfaces, such as Bezier or B-spline control surfaces. The differences between their control points define a transformation surface, which is used to transform tools directly or CAD geometry.[^R0091]

# Key facts

### Fitting and constraints
- Reference and springback meshes are each approximated by parametric surfaces; their control point differences define a transformation surface used to transform tools directly.[^R0091]
- Control points are constrained to move along lines defined by a base point and a direction, reducing free variables to one per control point; the deep drawing direction is along z.[^R0091]
- Using only 10% of mesh nodes for surface fitting reduced computation time by more than 80% while remaining accurate, but unused nodes in a region can distort the fit.[^R0091]

### Industrial results
- An overbending factor of 250% was used in the industrial case, significantly above the 130% rule of thumb used in industry.[^R0091]
- The maximum shape deviation dropped from 4.2 mm to 1.5 mm, a 64% reduction.[^R0091]

### Limitations
- SCO control surfaces only allow quasi 2D shape changes such as bending, torsion and camber.[^R0091]
- Detailed compensation needs many control points, which makes fitting unstable.[^R0091]

# Equations
- Bezier surface of degrees $n$ and $m$: $S(u,v)=\sum_{i=0}^{n}\sum_{j=0}^{m} B_i^n(u)\,B_j^m(v)\,P_{ij}$[^R0091], where $S$ is the surface point, $u,v$ are parameters, $B$ are Bernstein basis functions, and $P_{ij}$ are control points.
- Bernstein polynomial: $B_i^n(u)=\frac{n!}{i!(n-i)!}u^i(1-u)^{n-i}$[^R0091], where $n$ is the degree, $i$ the index, and $u\in[0,1]$ the parameter.

# Practical guidance
- Overbending factors well above the 130% industry rule of thumb may be needed; a 250% factor was used in the industrial case.[^R0091]
- Fit with a subset of mesh nodes to save computation time, but ensure nodes are present in every region, since unused nodes can distort the fit.[^R0091]

# Related concepts

- [springback compensation](/springback_residual/springback-compensation.md)
- [overbending factor](/springback_residual/overbending-factor.md)

[^R0091]: The development of a finite elements based springback compensation tool for sheet metal products (2005), p. 6, 8, 9, 10, 11, 14
