---
type: Equipment
title: three-node triangular element
description: Simplest two-dimensional finite element, linear in each coordinate, with shape functions given by triangular coordinates; usable for compressible elasticity and thermal analysis but not for incompressible plastic flow.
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

Simplest two-dimensional finite element, linear in each coordinate, with shape functions given by triangular coordinates; usable for compressible elasticity and thermal analysis but not for incompressible plastic flow.

# Key facts

- The plane-strain three-node triangle cannot be used in the usual way for incompressible behavior and should be avoided for elastoplastic analysis when incompressible plastic deformation dominates.[^R0582]
- Triangular coordinates p, q, r equal the relative areas of the subtriangles formed with an interior point, with r = 1 - p - q.[^R0582]

# Equations

- $N_1=p=\xi_1,\quad N_2=q=\xi_2,\quad N_3=r=1-\xi_1-\xi_2$ — Shape functions of the linear triangle in reference coordinates, equal to the triangular coordinates p, q, r.[^R0582]

# Related concepts

- [mini-element](/process_design_simulation/mini-element.md)
- [six-node quadratic triangular element](/process_design_simulation/six-node-quadratic-triangular-element.md)
- [incompressibility](/process_design_simulation/incompressibility.md)

[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 2, 3
