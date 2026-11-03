---
type: Model
title: shape function
description: Local interpolation functions, one per element node, that equal 1 at their own node and 0 at others and approximate the field inside an element from nodal values.
tags:
- shape function
- interpolation
- finite element
- nodal values
- continuity
- basis function
sources:
- id: R0121
  resource: /references/R0121.md
  title: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods)
- id: R0554
  resource: /references/R0554.md
  title: 'Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Shape functions are local interpolation (basis) functions defined per element, one for each node, used to approximate the unknown field inside the element. Each equals 1 at its own node and 0 at all other nodes of the element, so summing nodal values times shape functions returns those nodal values [^R0554] [^R0121]. They express element displacement from nodal displacements [^R0121].

# Key facts

### Definition and nodal property
- One local shape function is defined for each node of an element, so the local number of unknowns follows directly from the node count and field dimension [^R0554].
- A shape function takes the value 1 at its own node and 0 at all other nodes of the element [^R0554][^R0121].

### Continuity
- Linear shape functions give C0 continuity: the function is continuous but its derivatives are not [^R0554].
- Quadratic three-node elements improve precision for a fixed number of elements but are still only C0 [^R0554].
- Continuous first-derivative (C1) interpolation in a two-node element requires at least a cubic polynomial, because four conditions (two values and two slopes) must be satisfied [^R0554].

### Reproduction and summation
- Quadratic one-dimensional shape functions on a three-node element can reproduce any linear function exactly on that element [^R0554].
- For a consistent triangulation, the global linear shape functions sum to 1 everywhere in the domain [^R0554].

### Use in vector fields
- The same shape functions interpolate both displacement components, so the element displacement field is a sum of shape functions times nodal displacements [^R0121].

# Equations
- Displacement interpolation over an element with $n$ nodes: $u_x(x,y)=\sum_{i=1}^{n} N_i^e(x,y)\,u_{xi}$ and $u_y(x,y)=\sum_{i=1}^{n} N_i^e(x,y)\,u_{yi}$, where $N_i^e$ are the shape functions, $u_{xi}$ and $u_{yi}$ are nodal displacements in x and y, and $n$ is the number of element nodes [^R0121].
- Linear interpolation in element $e$: $\bar{T}(x)=T_e N_e(x)+T_{e+1}N_{e+1}(x)$, with $N_e(x)=\frac{x-x_{e+1}}{x_e-x_{e+1}}$ and $N_{e+1}(x)=\frac{x-x_e}{x_{e+1}-x_e}$, where $T_e$ and $T_{e+1}$ are nodal values at ends $x_e$ and $x_{e+1}$ and $N$ are linear shape functions [^R0554].

# Related concepts

- [stiffness matrix](/process_design_simulation/stiffness-matrix.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [finite element stiffness matrix](/process_design_simulation/finite-element-stiffness-matrix.md)
- [strain displacement matrix](/process_design_simulation/strain-displacement-matrix.md)
- [degree of freedom](/process_design_simulation/degree-of-freedom.md)
- [mesh](/process_design_simulation/mesh.md)

[^R0121]: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods) (), p. 10, 11
[^R0554]: Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 11, 12, 13, 14, 15, 16, 20, 21, 28, 29
