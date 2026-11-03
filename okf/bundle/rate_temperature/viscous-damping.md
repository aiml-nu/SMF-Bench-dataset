---
type: Model
title: viscous damping
description: Viscous damping adds stress proportional to strain rate, controlled separately by bulk and shear viscosities.
tags:
- viscous damping
- bulk viscosity
- shear viscosity
- strain rate
- damping
- material model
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
Viscous damping is a damping form in which the material develops additional stress proportional to the strain rate. The extra stress is proportional to the rate of elastic strain and is separated into volumetric and deviatoric parts. Bulk viscosity models damping from volume change, and shear viscosity models damping from deformation [^R0077].

# Key facts

### Stress response
- Viscous damping produces additional stresses proportional to the strain rate [^R0077].
- Added to a material model, it produces an extra stress proportional to the rate of elastic strain [^R0077].
- Bulk and shear viscosity coefficients separately control the volumetric and deviatoric viscous stresses [^R0077].

### Nonlinear formulation
- With geometric nonlinearity, the viscous stress is treated as a Cauchy stress in the spatial frame [^R0077].
- Its contribution to the second Piola-Kirchhoff stress is computed from the rate of the volume ratio and the inverse elastic Cauchy-Green tensor [^R0077].

### Analysis use
- Viscous damping can be used in both frequency and time domain analyses [^R0077].

# Equations
- Viscous stress: $S_q = \eta_b \dot{\varepsilon}_{el,vol} + \eta_v \dot{\varepsilon}_{el,dev}$ [^R0077], where $S_q$ is the viscous stress, $\eta_b$ is the bulk viscosity, $\dot{\varepsilon}_{el,vol}$ is the volumetric elastic strain rate, $\eta_v$ is the shear viscosity, and $\dot{\varepsilon}_{el,dev}$ is the deviatoric elastic strain rate.

# Related concepts

- [rayleigh damping](/rate_temperature/rayleigh-damping.md)
- [loss factor damping](/rate_temperature/loss-factor-damping.md)
- [damping](/rate_temperature/damping.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 374, 375, 490
