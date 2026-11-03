---
type: Property
title: added mass
description: Added mass is extra inertia that is not part of the material, possibly direction dependent, applied to domains, boundaries or edges for fluid loading or total mass adjustment.
tags:
- added mass
- inertia
- fluid loading
- mass distribution
- anisotropic
- dynamics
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
Added mass is extra inertia that does not belong to the material and may be anisotropic. It can be added to domains, boundaries or edges. It is used to represent fluid loading or to adjust the total mass of a model. [^R0077]

# Key facts
- Added mass can be specified as mass per unit volume, per unit area, per unit length, or as total mass. [^R0077]
- Added mass can be anisotropic; for example, a structure vibrating in a fluid adds inertia only in the direction normal to the boundary. [^R0077]
- A heavy but low-stiffness sheet can be modelled as added mass so that the base material data stay unchanged. [^R0077]
- Negative added mass can correct the total mass of a CAD-imported part that has lost mass through geometry simplification. [^R0077]

### Load options
- The Exclude contribution option switches off loads from added mass under frame acceleration from gravity or a rotating frame. [^R0077]

# Equations
- $f_m = -M \frac{\partial^2 u}{\partial t^2}$, the inertial force from added mass, where $f_m$ is the inertial force, $M$ is the diagonal mass distribution matrix, $u$ is displacement and $t$ is time. [^R0077]

# Practical guidance
- Use added mass to model a heavy but low-stiffness sheet without changing base material data. [^R0077]
- Use negative added mass to correct the total mass of a CAD-imported part that has lost mass through geometry simplification. [^R0077]

# Related concepts

- [gravity load](/process_design_simulation/gravity-load.md)
- [rayleigh damping](/rate_temperature/rayleigh-damping.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 383, 544
