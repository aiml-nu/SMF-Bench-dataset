---
type: Equipment
title: thin elastic layer
description: An elastic interface layer that couples two parts through normal and shear stiffnesses derived from material properties and layer thickness.
tags:
- thin elastic layer
- interface
- stiffness
- plane strain
- contact
- sheet metal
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
A thin elastic layer acts as an elastic and damping interface between two parts, either on an interior boundary or across a pair of boundaries. It couples the two boundaries through normal and shear springs. When these springs are derived from material data, their stiffness depends on the Young's modulus, Poisson's ratio, shear modulus and the physical layer thickness [^R0077].

# Key facts

### Geometry and placement
- The layer acts between two parts, on an interior boundary or on a pair of boundaries [^R0077].
- Material-based stiffness uses the layer thickness $d_s$ as the physical thickness of the elastic layer [^R0077].

### Stiffness model
- When stiffness is based on material data and layer thickness, the normal stiffness is computed assuming plane strain conditions [^R0077].
- The shear stiffness is isotropic in the tangential plane and equals the shear modulus divided by the layer thickness [^R0077].

### Validity
- Plane strain is a reasonable assumption when the elastic layer is softer than its surroundings, which is normally the case [^R0077].

# Equations
- Normal stiffness: $k_n = \frac{E(1-\nu)}{d_s(1+\nu)(1-2\nu)}$, where $k_n$ is the normal stiffness, $E$ is Young's modulus, $\nu$ is Poisson's ratio and $d_s$ is the layer thickness [^R0077].
- Shear stiffness: $k_t = \frac{G}{d_s} = \frac{E}{2 d_s (1+\nu)}$, where $k_t$ is the shear stiffness, $G$ is the shear modulus and $d_s$ is the layer thickness [^R0077].

# Practical guidance
- Use the plane strain normal stiffness form when the elastic layer is softer than its surroundings, which is the normal case [^R0077].

# Related concepts

- [spring foundation](/process_design_simulation/spring-foundation.md)
- [adhesion](/tribology/adhesion.md)
- [contact analysis](/process_design_simulation/contact-analysis.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 382, 540, 541
