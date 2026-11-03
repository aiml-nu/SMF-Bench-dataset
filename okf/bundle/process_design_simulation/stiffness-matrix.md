---
type: Model
title: stiffness matrix
description: Element and global matrices relating nodal unknowns to nodal forces in a finite-element system KU = F, assembled from element contributions.
tags:
- finite element
- stiffness matrix
- assembly
- sparsity
- bandwidth
- sheet metal forming
sources:
- id: R0118
  resource: /references/R0118.md
  title: Plane stress and plane strain (Chapter 4)
- id: R0554
  resource: /references/R0554.md
  title: 'Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The stiffness matrix is a matrix relating nodal displacements (unknowns) to nodal forces in a finite-element model. Element matrices are assembled into a global structural stiffness matrix K, whose order equals the total number of degrees of freedom, giving a linear system KU = F [^R0554][^R0118]. The stiffness matrix of a constant-thickness triangle is position-independent [^R0118].

# Key facts

### Size and order
- The order of an element (local) stiffness matrix equals the local number of degrees of freedom; a three-node triangle with a two-component displacement field gives a 6 by 6 local matrix [^R0554].
- The order of the global stiffness matrix must equal the total number of degrees of freedom nD [^R0554].

### Assembly
- The global matrix is the sum of element stiffness matrices, each built from integrals of the product of shape function derivatives weighted by material and geometric properties [^R0554].
- Assembly adds each local matrix into the rows and columns of its element nodes, so nonzero entries accumulate from all elements sharing those nodes [^R0554].

### Sparsity and bandwidth
- Element stiffness terms are zero when nodes do not belong to a common element, so the global matrix is sparse and banded for sequentially numbered one-dimensional meshes [^R0554].
- For general two-dimensional meshes the bandwidth grows, so node numbering is chosen to minimize bandwidth and solution time [^R0554].

### Boundary conditions
- Imposing a prescribed displacement at a node requires modifying the corresponding row of the global matrix; the modified matrix is symmetric once prescribed displacement terms are eliminated [^R0554].

### Constant-strain triangle
- For a constant-thickness triangle the stiffness matrix does not depend on position and reduces to the product of B transpose, D, B, thickness and area [^R0118].

# Equations
- $K_{mn}=\int_0^L ES\frac{dN_m}{dx}\frac{dN_n}{dx}\,dx$ gives global stiffness entries, where $E$ is Young's modulus, $S$ the cross-section area, $N$ the shape functions, and $L$ the element length [^R0554].
- $KU=F^E$ is the global linear system, where $K$ is the global stiffness matrix, $U$ the nodal displacements and $F^E$ the nodal external forces [^R0554].

# Practical guidance
- Choose node numbering to minimize the bandwidth of the global stiffness matrix and reduce solution time [^R0554].
- When prescribing a nodal displacement, modify the corresponding row of the global matrix as described above [^R0554].

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)
- [shape function](/process_design_simulation/shape-function.md)
- [constant strain triangle](/process_design_simulation/constant-strain-triangle.md)
- [degree of freedom](/process_design_simulation/degree-of-freedom.md)
- [variational principle](/process_design_simulation/variational-principle.md)
- [energy method](/process_design_simulation/energy-method.md)

[^R0118]: Plane stress and plane strain (Chapter 4) (2000), p. 9
[^R0554]: Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 24, 25, 26, 28
