---
type: Model
title: multiplicative decomposition of deformation gradient
description: Finite-strain kinematic assumption that splits the total deformation gradient multiplicatively into elastic and plastic parts via an intermediate unstressed configuration.
tags:
- deformation gradient
- finite strain
- elastoplasticity
- kinematics
- intermediate configuration
- plasticity
sources:
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
- id: R0108
  resource: /references/R0108.md
  title: 'On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The multiplicative decomposition splits the total deformation gradient into an elastic part and a plastic part, with an intermediate unstressed configuration between the reference and current states. It is used as the kinematic basis for finite deformation plasticity. The decomposition is written as $F = F^e F^p$ with both determinants positive [^R0108][^R0104].

# Key facts

### Structure of the decomposition
- The total deformation gradient is decomposed as $F = F^e F^p$, with $\det F^e > 0$ and $\det F^p > 0$ [^R0108].
- The decomposition passes through an intermediate unstressed configuration [^R0104].

### Non-uniqueness
- The intermediate unstressed configuration is not unique, because arbitrary local rotations can be superposed on it [^R0104].
- For elastically isotropic materials, the choice $F^e = V^e$ can be imposed to fix the non-uniqueness [^R0104].

# Equations
- $F = F^e F^p$, where $F$ is the total deformation gradient, $F^e$ is the elastic part and $F^p$ is the plastic part [^R0104][^R0108].
- $\det F^e > 0$ and $\det F^p > 0$, where $\det$ denotes the determinant of the respective tensor [^R0108].
- $F^e = V^e$ for elastically isotropic materials, where $V^e$ is the elastic left stretch tensor [^R0104].

# Related concepts

- [rate-dependent plasticity](/rate_temperature/rate-dependent-plasticity.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [generalized standard material](/plasticity/generalized-standard-material.md)

[^R0104]: Mechanics of Materials: Plasticity (2016), p. 15
[^R0108]: On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework (2014), p. 4
