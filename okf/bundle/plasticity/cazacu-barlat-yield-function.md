---
type: Model
title: cazacu-barlat yield function
description: The Cazacu-Barlat yield function is a pressure-insensitive, anisotropic extension of Drucker's criterion that uses a tension-compression asymmetry parameter c.
tags:
- yield function
- anisotropy
- cazacu-barlat
- tension-compression asymmetry
- sheet metal
- plasticity
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Cazacu-Barlat yield function is a pressure-insensitive yield criterion for metals that accounts for the strength-differential (SD) effect through a tension-compression asymmetry parameter c. It extends Drucker's criterion by replacing the isotropic invariants J2 and J3 with anisotropic versions. It has been used as a benchmark against KV'12 for AA6016-T4.

# Key facts

### Formulation
- The function is pressure-insensitive and encodes the SD effect, with c capturing tension-compression asymmetry [^R0043][^R0047]
- The shear yield stress relative to the tensile yield stress is fixed by the asymmetry parameter c [^R0043]
- The function replaces isotropic J2 and J3 of Drucker's criterion with anisotropic versions, but uses one function for both terms, which limits its ability to capture anisotropy [^R0047]

### Applications and performance
- The model was applied to magnesium and titanium [^R0043]
- For AA6016-T4 fitted with 16 uniaxial and biaxial data, the Cazacu-Barlat model gave an error of 0.0007 versus 0.0006 for KV'12S [^R0047]

# Equations
- Yield function: $f(J_2,J_3)=J_2^{3/2}-cJ_3=\tau_y^3$, where $J_2$ and $J_3$ are the second and third stress deviator invariants, $\tau_y$ is the pure-shear yield stress, and $c$ is a material parameter [^R0043]
- Asymmetry parameter: $c=\frac{3\sqrt{3}(\sigma_t^3-\sigma_c^3)}{2(\sigma_t^3+\sigma_c^3)}$, where $\sigma_t$ and $\sigma_c$ are the tensile and compressive yield stresses; $c$ reduces to zero for symmetric yielding [^R0043]
- Anisotropic form: $f=(J_2')^{3}-c(J_3')^{2}=k^{6}$, where $J_2'$ and $J_3'$ are anisotropic invariants, $c$ is a constant, and $k$ is a yield-related stress scale [^R0047]

# Related concepts

- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [third deviatoric stress invariant](/plasticity/third-deviatoric-stress-invariant.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [anisotropic yield function](/plasticity/anisotropic-yield-function.md)
- [drucker yield criterion](/plasticity/drucker-yield-criterion.md)
- [stress invariants](/plasticity/stress-invariants.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 33, 58
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 2, 9, 10
