---
type: Model
title: deformation gradient
description: The deformation gradient F is a two-point tensor mapping material line and volume elements to their spatial counterparts, with determinant J giving volume change and density ratio.
tags:
- deformation gradient
- finite strain
- polar decomposition
- continuum mechanics
- jacobian
- lagrangian
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0322
  resource: /references/R0322.md
  title: 'Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The deformation gradient F is a two-point tensor that relates line segments in the reference (material) configuration to those in the current (spatial) configuration; it maps material line elements dX into spatial line elements dx [^R0322]. It combines material and spatial frames and is not symmetric [^R0077]. Its determinant J gives the ratio of current to reference volume elements and therefore the volume change and density ratio in finite deformation [^R0322][^R0077].

# Key facts

### Definition and frames
- F is the derivative of current position with respect to reference position, F = \partial x/\partial X, and maps dX into dx [^R0322].
- F is a two-point tensor combining material and spatial frames and is not symmetric [^R0077].
- F is not objective by itself [^R0077].
- Formulations for both small and finite deformations are total Lagrangian: stress and deformation are referred to the material configuration [^R0077].

### Volume and density
- The determinant J = det F gives the ratio of current to reference volume elements [^R0322][^R0077].
- Density relates to J by rho = rho0/J; J = 1 for rigid or incompressible isochoric processes, J > 1 is expansion, and J < 1 is compression [^R0077].
- The variable solid.rho is the initial density rho0, not the current density; current density is obtained as solid.rho/solid.J [^R0077].

### Decompositions
- Polar decomposition F = RU splits deformation into a proper orthogonal rotation R and a symmetric right stretch tensor U; all deformation information is contained in U [^R0077].
- The right Cauchy-Green tensor C = F^T F is symmetric and positive definite, independent of rigid rotation, and its eigenvalues are the squared principal stretches [^R0077].

# Equations
- Displacement form: $F=I+\nabla_X u$, where $I$ is the identity tensor, $\nabla_X u$ is the gradient of displacement with respect to material coordinates [^R0077].
- Position form: $F=\partial x/\partial X$, $F_{iJ}=\partial x_i/\partial X_J$, where $x$ is current position and $X$ is reference position [^R0322].
- Volume ratio: $J=\det F=\frac{dV}{dV_0}=\frac{\rho_0}{\rho}$, where $dV$ and $dV_0$ are current and initial volume elements, $\rho_0$ is initial density and $\rho$ is current density [^R0077].
- Volume change: $dv=\det(F)\,dV=J\,dV$, where $dv$ is the current volume element, $dV$ the reference volume element and $J$ the Jacobian [^R0322].
- Right polar decomposition: $F = R U$, where $R$ is the rotation tensor and $U$ the right stretch tensor in the material frame [^R0077].
- Right Cauchy-Green tensor: $C = F^{T} F$, where $F$ is the deformation gradient [^R0077].

# Related concepts

- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [principal stretch](/plasticity/principal-stretch.md)
- [green-lagrange strain](/plasticity/green-lagrange-strain.md)
- [engineering strain](/plasticity/engineering-strain.md)
- [green strain tensor](/plasticity/green-strain-tensor.md)
- [cauchy stress](/plasticity/cauchy-stress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 203, 204, 205, 206, 207
[^R0322]: Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1) (2010), p. 17, 21
