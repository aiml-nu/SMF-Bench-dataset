---
type: Equipment
title: spring foundation
description: A spring foundation is a boundary condition connecting a structure or rigid domain to fixed ground through a spring, with optional damping.
tags:
- spring foundation
- boundary condition
- hooke's law
- damping
- loss factor
- elastic support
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
A spring foundation connects a structure or rigid domain to fixed ground at a point, using a translational or rotational spring. The spring force is proportional to displacement in the opposite direction, measured relative to an optional stress-free offset. Damping may be added through a loss factor. [^R0077]

# Key facts

### Definition and specification
- A spring foundation connects the structure to a fixed ground, whereas a thin elastic layer acts between two parts. [^R0077]
- It can be defined by a spring constant matrix (isotropic, diagonal, symmetric or anisotropic) or by a force as a function of extension. [^R0077]
- If spring stiffness is not constant, the force can be specified directly as a function of displacement. [^R0077]

### Spring behaviour
- The spring force is proportional to displacement in the opposite direction (Hooke's law), with an optional deformation offset describing the stress-free state. [^R0077]

### Damping
- Loss factor damping multiplies the spring matrix or force vector, either by a single scalar or per component. [^R0077]
- Structural loss factor damping for a spring is relevant only in frequency domain analysis. [^R0077]

### Stiffness from material data
- The use material data option computes spring stiffness from elastic moduli and layer thickness. [^R0077]

# Equations
- Spring force per unit area: $f_s = K(u - u_0)$, where $f_s$ is the spring force per unit area, $K$ is the stiffness matrix, $u$ is the displacement and $u_0$ is the stress-free offset. [^R0077]
- Young's modulus from bulk and shear moduli: $E = \frac{9KG}{3K+G}$, where $E$ is Young's modulus, $K$ is the bulk modulus and $G$ is the shear modulus. [^R0077]
- Poisson's ratio from bulk and shear moduli: $\nu = \frac{3K-2G}{2(3K+G)}$, where $\nu$ is Poisson's ratio, $K$ is the bulk modulus and $G$ is the shear modulus. [^R0077]

# Practical guidance
- Use the material data option when spring stiffness should be derived from elastic moduli and layer thickness. [^R0077]

# Related concepts

- [thin elastic layer](/process_design_simulation/thin-elastic-layer.md)
- [loss factor damping](/rate_temperature/loss-factor-damping.md)
- [rigid domain](/process_design_simulation/rigid-domain.md)
- [rayleigh damping](/rate_temperature/rayleigh-damping.md)
- [viscous damping](/rate_temperature/viscous-damping.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 379, 380, 507, 508, 535, 536, 540
