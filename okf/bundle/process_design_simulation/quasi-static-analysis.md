---
type: Operation
title: quasi-static analysis
description: Quasi-static analysis is a solution setting that neglects mass and inertia effects, giving a more efficient solution when loading varies slowly relative to the system's natural frequencies.
tags:
- quasi-static
- inertia
- time-stepping
- bdf
- creep
- viscoelasticity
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
Quasi-static analysis is a structural analysis option that neglects inertia by removing second-order time derivatives of displacement, so no mass matrix is formed. It is intended for problems where the loading varies slowly compared with the system's natural frequencies. It is commonly used for viscoelastic, creep and viscoplastic problems, and for shell dynamics in which mass effects are ignored.

# Key facts

### Formulation
- Quasi-static treatment removes second-order time derivatives of displacement so no mass matrix is created, giving more efficient solutions for slowly varying problems [^R0077]
- Quasi-static treatment has no mass effects and gives a more efficient solution when time variation is slow compared with the natural frequencies of the system [^R0077]
- Quasi-static mode removes second-order time derivatives and gives a more efficient solution when time variation is slow relative to the natural frequencies [^R0077]

### Applicability
- For creep problems, and sometimes viscoelasticity, the problem can be treated as quasi-static [^R0077]
- This also applies when time dependence exists only in another physics such as transient heat transfer causing thermal strains [^R0077]

### Time stepping
- With quasi-static selected, the automatic time stepping changes from Generalized alpha to BDF [^R0077]
- Selecting quasi-static changes the default time-stepping solver from Generalized alpha to BDF [^R0077]
- Selecting quasi-static changes the default time-stepping solver from Generalized alpha to BDF [^R0077]

# Equations
No equations are given in the source notes.

# Practical guidance
- Use quasi-static treatment when loading varies slowly relative to the natural frequencies of the system, since this gives a more efficient solution [^R0077][^R0077]
- Consider quasi-static treatment for creep problems and sometimes viscoelasticity, including cases where only another physics (such as transient heat transfer producing thermal strains) is time dependent [^R0077]

# Related concepts

- [viscoelasticity](/rate_temperature/viscoelasticity.md)
- [creep dissipation density](/rate_temperature/creep-dissipation-density.md)
- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [shell midsurface kinematics](/process_design_simulation/shell-midsurface-kinematics.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 192, 424, 615
