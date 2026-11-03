---
type: Model
title: drucker-prager yield criterion
description: Pressure-dependent cone yield criterion in which yielding depends on mean stress through a frictional parameter, unlike von Mises J2 plasticity.
tags:
- yield criterion
- drucker-prager
- pressure dependent
- plasticity
- soils rocks
- concrete
aliases:
- Drucker-Prager yield criterion
sources:
- id: R0016
  resource: /references/R0016.md
  title: Microstructural-informed plasticity with reinforcement learning guided data exploration
- id: R0037
  resource: /references/R0037.md
  title: Yield Surface (Metal Plasticity - Lesson 2)
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Drucker-Prager yield criterion is a pressure-dependent yield model developed in the 1950s. It states that yielding occurs when the octahedral shear stress overcomes cohesive and frictional resistance, producing a cone in principal stress space. Its dependence on mean effective pressure distinguishes it from von Mises J2 plasticity, which does not depend on pressure [^R0016][^R0104]. It is used mainly for brittle materials such as concrete, and for soils and rocks [^R0037][^R0104].

# Key facts

### Origin and scope
- Drucker-Prager is one of the classical models alongside von Mises J2 plasticity (1910s), and it depends on mean effective pressure whereas J2 does not [^R0016].
- The criterion is mostly used for brittle materials such as concrete rather than metals [^R0037].
- It is a pressure-dependent cone yield condition for soils and rocks, where shear strength depends on hydrostatic stress through a frictional parameter [^R0104].

### Conditions and limitations
- For the Drucker-Prager cone to be physically meaningful, the frictional parameter must be less than sqrt(3) [^R0104].
- When applied to porous rocks, the cone overestimates yield stress at high pressure and poorly predicts inelastic volume change, so an ellipsoidal cap is often added [^R0104].

# Equations
- $f=\sqrt{J_2}+\frac{1}{3}aI_1-k=0$ is the Drucker-Prager yield condition [^R0104], where $J_2$ is the second invariant of the deviatoric stress, $a$ is the frictional parameter, $I_1$ is the first stress invariant, and $k$ is the yield stress in simple shear [^R0104].

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [constitutive model calibration](/process_design_simulation/constitutive-model-calibration.md)
- [gurson yield criterion](/plasticity/gurson-yield-criterion.md)
- [non-associative plasticity](/plasticity/non-associative-plasticity.md)

[^R0016]: Microstructural-informed plasticity with reinforcement learning guided data exploration (2021), p. 4
[^R0037]: Yield Surface (Metal Plasticity - Lesson 2) (2019), p. 4
[^R0104]: Mechanics of Materials: Plasticity (2016), p. 8
