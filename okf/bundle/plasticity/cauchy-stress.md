---
type: Property
title: cauchy stress
description: 'Cauchy stress is the true stress: force per unit deformed (current-configuration) area, represented as a symmetric tensor.'
tags:
- stress
- cauchy stress
- true stress
- tensor
- von mises
- objective rate
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0322
  resource: /references/R0322.md
  title: 'Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1)'
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cauchy stress is force divided by the deformed area, measured in fixed spatial directions in the current configuration, and is also called true stress [^R0077][^R0322]. It is a symmetric tensor, a consequence of equilibrium applied to a continuum [^R0555]. In this knowledge base, "stress" always refers to Cauchy stress [^R0555].

# Key facts

### Definition and sign convention
- Cauchy stress is force divided by deformed area and is a symmetric tensor [^R0077].
- It relates real force intensities on planes defined in the current deformation state [^R0555].
- Positive normal stress means tension [^R0077].
- Pressure is positive in compression and equals minus one third of the trace of the Cauchy stress [^R0077][^R0555].

### Invariants and principal stresses
- The first, second and third stress invariants J1, J2, J3 are the trace, quadratic invariant and determinant of the stress tensor [^R0555].
- Principal stresses are the eigenvalues of the stress tensor [^R0555].

### Effective stress and rates
- Von Mises (effective) stress is computed as the square root of 3 J2 of the deviatoric Cauchy stress [^R0077].
- The material time derivative of the Cauchy stress is not objective, so objective rates such as the Jaumann co-rotational rate must be used in constitutive equations [^R0322].

# Equations
- Von Mises effective stress: $\sigma_{mises}=\sqrt{3J_2(\sigma)}$, where $J_2$ is the second invariant of the deviatoric Cauchy stress [^R0077].
- Pressure: $p=-\tfrac{1}{3}\mathrm{trace}(\sigma)$, where $\mathrm{trace}(\sigma)$ is the sum of normal stresses and $p$ is positive in compression [^R0077][^R0555].
- First invariant: $J_1=\mathrm{trace}(\sigma)=\sigma_{11}+\sigma_{22}+\sigma_{33}$ [^R0555].
- Jaumann co-rotational rate: $\overset{\nabla}{\sigma}=\dot\sigma+\sigma W-W\sigma$, where $\dot\sigma$ is the material time derivative and $W$ is the spin tensor [^R0322].

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [stress measures](/plasticity/stress-measures.md)
- [lode angle](/plasticity/lode-angle.md)
- [second piola-kirchhoff stress](/plasticity/second-piola-kirchhoff-stress.md)
- [deviatoric stress](/plasticity/deviatoric-stress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 222, 223, 224, 232
[^R0322]: Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1) (2010), p. 21, 22
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 2, 3, 4
