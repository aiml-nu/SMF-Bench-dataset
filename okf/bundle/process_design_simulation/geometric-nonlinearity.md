---
type: Model
title: geometric nonlinearity
description: Geometric nonlinearity is the large-deformation formulation in which strain and stress measures switch to Green-Lagrange strain and second Piola-Kirchhoff stress, with defaults and overrides set per study step and domain.
tags:
- nonlinear
- large deformation
- green-lagrange
- piola-kirchhoff
- study step
- membrane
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
Geometric nonlinearity describes large-deformation behaviour in which the deformed configuration and large rotations or displacements affect equilibrium as well as the stress and strain measures. When it is enabled, engineering strain is replaced by Green-Lagrange strain and stress by second Piola-Kirchhoff stress, within a total Lagrangian formulation. [^R0077]

# Key facts

### Formulation
- When geometric nonlinearity is enabled, the engineering strain is replaced by the Green-Lagrange strain and the stress by the second Piola-Kirchhoff stress. [^R0077]
- The program uses a total Lagrangian formulation to solve geometrically nonlinear problems. [^R0077]
- The change from engineering to Green-Lagrange strain matters only when strains are large, unless linear strains are forced. [^R0077]
- Integrating Cauchy stress over the deformed boundary or first Piola-Kirchhoff stress over the undeformed boundary gives the same resultant force or moment. [^R0077]

### When it is required or recommended
- Geometric nonlinearity is required for contact, fluid-structure interaction and hyperelastic materials, and is usually recommended whenever a moving mesh is present. [^R0077]
- For the membrane interface, geometric nonlinearity is almost always needed because nonlinear effects supply the transverse stiffness. [^R0077]
- For membranes, geometric nonlinearity (stress stiffening) supplies out-of-plane stiffness and must be selected in the study step for prestress effects. [^R0077]
- Fluid-structure interaction with large deformations should have Include geometric nonlinearity selected in the study settings. [^R0077]

### Defaults and overrides
- In a geometrically nonlinear study step the default is a large strain formulation in all domains. [^R0077]
- Selecting the Force linear strains check box forces a small strain formulation in a domain regardless of the study step setting; it is off by default to preserve model properties. [^R0077]
- The same large-strain default and Force linear strains override apply to boundaries or edges in the relevant interface settings. [^R0077]
- With inelastic deformation, multiplicative decomposition is the default for elastic strain, and additive decomposition can be selected instead. [^R0077]
- The assumption of additivity may be questionable if results differ significantly between the two decompositions. [^R0077]
- With multiplicative decomposition, the order of material subnodes matters because inelastic deformations are assumed to occur in the order the subnodes appear in the model tree. [^R0077]

### Solution strategy
- Path-dependent problems such as plasticity or friction must be solved incrementally, whereas elastic problems with large rotations can often be solved in one static step. [^R0077]

### Beams
- Beams with large displacements but small strains use a co-rotational formulation: each element is split into rigid translation and rotation plus a linear local response. [^R0077]
- Because each beam element is assumed linear, a fine mesh is needed when the deformed beam curvature is large. [^R0077]

# Equations
- Green-Lagrange strain tensor: $\varepsilon_{ij}=\frac{1}{2}\left(\frac{\partial u_i}{\partial X_j}+\frac{\partial u_j}{\partial X_i}+\frac{\partial u_k}{\partial X_i}\frac{\partial u_k}{\partial X_j}\right)$, where $u_i$ is the displacement component, $X_j$ is the undeformed (material) position, and $\varepsilon_{ij}$ is the strain component. [^R0077]

# Practical guidance
- Enable geometric nonlinearity for contact, fluid-structure interaction, hyperelastic materials, or moving meshes. [^R0077]
- Select the study step's geometric nonlinearity for membrane prestress effects. [^R0077]
- Use incremental solution for plasticity or friction, and consider a fine beam mesh where curvature is large. [^R0077]
- Use Force linear strains only where small-strain behaviour is intended for a domain. [^R0077]

# Related concepts

- [plasticity](/plasticity/plasticity.md)
- [linear elastic material](/plasticity/linear-elastic-material.md)
- [hyperelastic material](/plasticity/hyperelastic-material.md)
- [green-lagrange strain](/plasticity/green-lagrange-strain.md)
- [second piola-kirchhoff stress](/plasticity/second-piola-kirchhoff-stress.md)
- [follower load](/process_design_simulation/follower-load.md)
- [contact analysis](/process_design_simulation/contact-analysis.md)
- [membrane](/process_design_simulation/membrane.md)
- [beam](/process_design_simulation/beam.md)
- [prestress](/process_design_simulation/prestress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 20, 133, 134, 135, 138, 435, 436, 449, 451, 672, 696, 805, 834
