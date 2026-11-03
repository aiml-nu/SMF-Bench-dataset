---
type: Property
title: green-lagrange strain
description: Green-Lagrange strain is a finite, rotation-independent strain measure based on the deformation gradient, used in place of engineering strain in geometrically nonlinear analysis.
tags:
- strain measures
- green-lagrange
- finite strain
- geometric nonlinearity
- deformation gradient
- constitutive models
aliases:
- green lagrange strain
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
Green-Lagrange strain is a large-strain measure based on the deformation gradient, used in place of engineering strain in large deformation analysis. It stays valid under rigid body rotation, which engineering strain does not. It is strongly nonlinear in displacement and is the strain measure intended for geometrically nonlinear problems [^R0077][^R0077].

# Key facts

### Role and limitations of engineering strain
- Green-Lagrange strain replaces engineering strain when geometric nonlinearity is enabled [^R0077].
- Engineering strain cannot represent a rigid rotation of an unstrained body without giving spurious strain, so it is unsuitable for general geometrically nonlinear problems [^R0077].
- Pure rigid rotation produces strain when engineering strain is used [^R0077].

### Properties
- It is symmetric and rotation-independent in the material frame, and is natural in Lagrangian descriptions [^R0077].
- It is unaffected by rigid body rotation [^R0077].
- It is strongly nonlinear with respect to displacement, even for uniaxial loading, although it gives strains in material directions [^R0077].
- For small strain it approaches engineering strain, which makes it a common choice for small strain, finite rotation constitutive models [^R0077].

### Worked values
- Stretching an object to twice its length gives a Green-Lagrange strain of 1.5 in the stretching direction [^R0077][^R0077].
- Compressing an object to half its length gives a Green-Lagrange strain of -0.375 [^R0077][^R0077].

### Notation
- In geometrically nonlinear analysis the strain symbol should be interpreted as Green-Lagrange strain; in geometrically linear analysis it is engineering strain [^R0077].

# Equations
- Green-Lagrange strain tensor: $\varepsilon = \frac{1}{2}\left(F^{T}F - I\right)$, where $\varepsilon$ is the strain tensor, $F$ is the deformation gradient and $I$ is the identity tensor [^R0077].
- Equivalent form: $\varepsilon = \frac{1}{2}(C - I) = \frac{1}{2}(F^{T}F - I)$, where $C$ is the right Cauchy-Green tensor [^R0077].
- Deformation gradient: $F = \frac{\partial x}{\partial X} = I + \nabla u$, where $x$ are current coordinates, $X$ are material coordinates and $u$ is displacement [^R0077].

# Practical guidance
- Use Green-Lagrange strain when geometric nonlinearity is enabled, rather than engineering strain [^R0077][^R0077].
- For small strain with finite rotation, Green-Lagrange strain is a common choice for constitutive models [^R0077].

# Related concepts

- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [second piola-kirchhoff stress](/plasticity/second-piola-kirchhoff-stress.md)
- [cauchy stress](/plasticity/cauchy-stress.md)
- [deformation gradient](/plasticity/deformation-gradient.md)
- [engineering strain](/plasticity/engineering-strain.md)
- [right cauchy-green deformation tensor](/plasticity/right-cauchy-green-deformation-tensor.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 20, 128, 129, 207, 208
