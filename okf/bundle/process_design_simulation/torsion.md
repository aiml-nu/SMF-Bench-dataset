---
type: Phenomenon
title: torsion
description: Torsion is the twisting of a section under torque, producing shear stresses; non-circular sections require solving a PDE over the cross section, often via the Prandtl stress function.
tags:
- torsion
- shear stress
- torsional rigidity
- prandtl stress function
- torsional constant
- sheet metal
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Torsion is the twisting of a section under torque, in which shear stresses arise from the rotation of adjacent planes about a common axis. Torsional rigidity of a non-circular section cannot generally be found in closed form and requires solving a partial differential equation over the cross section[^R0077]. The Prandtl stress function is used for this because it gives simpler boundary conditions[^R0077].

# Key facts

### Definition and behaviour
- Twisting stress is produced by shear stresses from rotation of adjacent planes about a common axis[^R0192].
- Torsional strength is a material's resistance to twisting or torque, and the resulting stresses are shear stresses[^R0192].

### Non-circular sections
- Torsional rigidity of a non-circular section cannot generally be found in closed form and requires solving a partial differential equation over the cross section[^R0077].
- COMSOL uses the Prandtl stress function because it gives simpler boundary conditions[^R0077].

### Torsional constant and section modulus
- For a singly connected section, the torsional constant is J = 2 times the integral of the stress function over the area, with the stress function equal to zero on the boundary[^R0077].
- Saint-Venant torsion stresses are the stress function derivatives divided by J, scaled by the twisting moment[^R0077].
- The torsional section modulus is J divided by the maximum gradient magnitude of the stress function[^R0077].

# Equations
- Torsional constant: $J=2\int_A \phi\,dA$, where $J$ is the torsional constant, $\phi$ is the Prandtl stress function, and $A$ is the cross-section area[^R0077].
- Torsional section modulus: $W_t=\frac{J}{\max|\nabla\phi|}$, where $W_t$ is the torsional section modulus, $J$ is the torsional constant, and $\nabla\phi$ is the gradient of the stress function[^R0077].

# Related concepts

- [beam cross section properties](/process_design_simulation/beam-cross-section-properties.md)
- [warping](/process_design_simulation/warping.md)
- [von mises effective stress](/process_design_simulation/von-mises-effective-stress.md)
- [shear strength](/plasticity/shear-strength.md)
- [bending stress](/plasticity/bending-stress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 779, 780
[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 3, 4
