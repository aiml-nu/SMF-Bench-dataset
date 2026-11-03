---
type: Property
title: external stress
description: External stress is an additional stress contribution applied outside the constitutive relation, either added to the total stress tensor or acting only as an extra load.
tags:
- stress
- external load
- constitutive relation
- pore pressure
- piola-kirchhoff
- section forces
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
External stress is an additional stress contribution that sits outside the constitutive relation. It may be added to the total stress tensor or act only as an extra load. It can be specified as a second Piola-Kirchhoff stress tensor, as section forces, or as an axial stress, and it can also enter as pore pressure with a Biot-Willis coefficient.

# Key facts

### Definition and input forms
- External stress is an additional stress contribution not part of the constitutive relation [^R0077] [^R0077].
- It can be given as a second Piola-Kirchhoff stress tensor [^R0077] [^R0077].
- It can be given as section forces: in-plane force, moment, and out-of-plane shear force [^R0077].
- It can be given as an axial stress [^R0077] [^R0077].

### Pore pressure input
- For pore pressure input, the effective stress contribution uses the Biot-Willis coefficient to set the fraction of pore pressure acting [^R0077].
- The default Biot-Willis coefficient is taken from the material [^R0077].

### Circular dependency
- Selecting a stress tensor from the same physics interface as the External Stress node causes a circular dependency error, because the stress would depend on itself [^R0077] [^R0077].

# Equations
- Pore pressure contribution to effective stress: the fraction of pore pressure acting is set by the Biot-Willis coefficient $\alpha$, where $p$ is pore pressure and $\alpha p$ is the effective contribution [^R0077]. The source notes do not give the explicit formula.

# Practical guidance
- Do not reference a stress tensor from the same physics interface in which the External Stress node resides, as this creates a circular dependency error [^R0077] [^R0077].

# Related concepts

- [initial stress and strain](/process_design_simulation/initial-stress-and-strain.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 479, 630, 808, 809
