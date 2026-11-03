---
type: Operation
title: mixed formulation
description: A mixed u-p finite element formulation adds pressure (mean stress) as an interpolated unknown to avoid volumetric locking in nearly incompressible materials.
tags:
- mixed formulation
- nearly incompressible
- volumetric locking
- pressure
- finite element
- u-p formulation
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The mixed formulation is a finite element approach for nearly incompressible materials in which pressure (mean stress) is added as an extra interpolated degree of freedom alongside displacement. This avoids volumetric locking. Selecting the Nearly incompressible option in the material settings activates it [^R0077].

# Key facts

### Formulation
- Selecting the Nearly incompressible material check box adds pressure (mean stress) as an extra degree of freedom, forming a mixed (u-p) formulation [^R0077].
- The pressure shape function is continuous Lagrangian with an order one below the displacement shape functions, and it is discontinuous across domain boundaries to allow changes in material properties [^R0077].

### Why it is needed
- Nearly incompressible behaviour with displacement-only interpolation is unstable: small volumetric strain errors are amplified by the high bulk modulus, which can underestimate deformation [^R0077].

### When to use
- The mixed formulation is recommended when Poisson's ratio approaches 0.5 for an isotropic material [^R0077].

### Element and solver considerations
- Linear displacement elements are not recommended where mixed formulation is on [^R0077].
- Some iterative solvers fail because the stiffness matrix becomes indefinite when mixed formulation is used [^R0077].

# Equations
- Pressure (mean stress) from the stress tensor: $p = -\frac{1}{3}\mathrm{trace}(s)$, where $p$ is the pressure, $s$ is the stress tensor, and trace is the sum of its diagonal components [^R0077].
- Auxiliary constraint forcing the interpolated pressure to equal the strain-based pressure: $\frac{p_w}{\kappa} - \frac{p}{\kappa} = 0$, where $p_w$ is the interpolated pressure, $p$ is the strain-based pressure, and $\kappa$ is the bulk modulus [^R0077].

# Practical guidance
- Use a pressure shape function one order lower than the displacement shape function [^R0077].
- Avoid linear displacement elements when mixed formulation is on, and be aware that some iterative solvers may fail because the stiffness matrix becomes indefinite [^R0077].

# Related concepts

- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [shape function](/process_design_simulation/shape-function.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 63, 93, 94
