---
type: Operation
title: reduced integration
description: Reduced integration uses fewer Gauss points than needed for exact integration of an element term, cutting computational cost and relieving locking.
tags:
- reduced integration
- gauss points
- locking
- shell elements
- plasticity
- finite elements
sources:
- id: R0343
  resource: /references/R0343.md
  title: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library)
- id: R0582
  resource: /references/R0582.md
  title: 'Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Reduced integration evaluates an element's stiffness or internal force terms with fewer Gauss points than exact integration would require. It is applied to terms such as bending or volumetric (penalty) contributions. The approach reduces the number of expensive local computations per element.

# Key facts

### Purpose and cost
- Plasticity requires local computations at each Gauss point, which is expensive; reduced integration halves the number of Gauss points for a given shape function order and element type, speeding up computation significantly [^R0343]
- The method uses fewer Gauss points per element to cut the cost of local plastic computations at each integration point [^R0343]

### Locking relief
- Reduced integration of bending terms is a remedy for shell locking [^R0582]
- It is used when fewer Gauss points than needed for exact integration of a term relieve locking, commonly for bending or volumetric terms [^R0582]

### Specific applications
- A one-point Gauss reduced integration is used for the penalty (volumetric) term of the bilinear quadrilateral in incompressible flow [^R0582]

# Related concepts

- [large strain plasticity](/plasticity/large-strain-plasticity.md)
- [locking](/process_design_simulation/locking.md)
- [thin shell element](/process_design_simulation/thin-shell-element.md)
- [incompressibility](/process_design_simulation/incompressibility.md)

[^R0343]: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library) (2023), p. 9
[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 7, 16
