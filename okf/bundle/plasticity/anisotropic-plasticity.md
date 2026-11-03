---
type: Model
title: anisotropic plasticity
description: Plane stress plastic flow theory for orthotropic sheet metals based on four planar macroscopic double slip modes, predicting flow stress and plastic strain ratio for any loading orientation.
tags:
- anisotropic plasticity
- sheet metal
- orthotropic
- plane stress
- flow stress
- plastic strain ratio
sources:
- id: R0126
  resource: /references/R0126.md
  title: A plane stress anisotropic plastic flow theory for orthotropic sheet metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Anisotropic plasticity here refers to a plane stress plastic flow theory for orthotropic sheet metals, built on planar macroscopic double slips. It describes flow stress and plastic strain ratio beyond initial yielding for any loading orientation. The plastic flow is represented by four equivalent macroscopic slip modes at 45 degrees to the principal loading directions. The flow function is strictly convex in principal stress space under the stated conditions.

# Key facts

### Scope and models
- The theory describes plastic strain ratio and flow stress beyond initial yielding, taken as plastic strain above 1%, for any loading orientation angle [^R0126]
- It includes anomalous flow, where the biaxial strain ratio exceeds the uniaxial one when the uniaxial strain ratio is below 1 [^R0126]
- Three orthotropic models with 8, 12 and 16 anisotropic material parameters were built and applied to ten commercial aluminum sheets [^R0126]
- Model parameters can be found from one equal biaxial tension test and three, five or seven uniaxial tension tests for the 8, 12 and 16 parameter models respectively [^R0126]

### Slip kinematics
- Plastic flow in a planar sheet under plane stress is described by four equivalent macroscopic slip modes at 45 degrees to the principal loading directions, comprising out-of-plane and in-plane shear modes [^R0126]
- An arbitrary plastic flow is kinematically admissible if five or more independent slips are activated [^R0126]
- For planar flow without out-of-plane shear, a minimum of three independent slips is required [^R0126]

### Convexity
- The flow function is strictly convex in principal stress space when the stress exponent exceeds 1 and the viscosity coefficients are positive [^R0126]

# Equations
- Effective shear stress from resolved shear stresses on the four slip modes: $s = \left(\frac{s_1^a}{g_1}+\frac{s_2^a}{g_2}+\frac{s_3^a}{2j_3}+\frac{s_4^a}{2j_4}\right)^{1/a}$, where $s$ is the effective shear stress, $s_i$ the resolved shear stress on slip mode $i$, $a$ the stress exponent, and $g_1, g_2, j_3, j_4$ the viscosity-like coefficients of each mode [^R0126]
- Plastic work rate per unit volume: $\dot{W}^p = r_1\dot{e}_1 + r_2\dot{e}_2$, where $r_1, r_2$ are principal stresses and $\dot{e}_1, \dot{e}_2$ are principal plastic strain rates [^R0126]

# Related concepts

- [plastic strain ratio](/plasticity/anisotropy-coefficient-r.md)
- [flow stress](/plasticity/flow-stress.md)
- [yield surface](/plasticity/yield-surface.md)
- [equal biaxial tension](/testing_characterisation/equal-biaxial-tension.md)
- [springback](/springback_residual/springback.md)

[^R0126]: A plane stress anisotropic plastic flow theory for orthotropic sheet metals (2006), p. 25, 27, 30, 31, 33, 34, 35
