---
type: Model
title: loss factor damping
description: Loss factor damping models inherent structural damping in the frequency domain by scaling the elastic constitutive matrix with a complex factor built from a scalar or matrix loss factor.
tags:
- damping
- loss factor
- frequency domain
- constitutive matrix
- complex stiffness
- material damping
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
Loss factor damping represents structural damping by multiplying the elastic constitutive matrix by a complex factor (1 + j*eta_s), where eta_s is the structural loss factor. It is frequency independent and used only in frequency-domain analysis, where it represents inherent material damping [^R0077]. The loss factor is defined as the energy dissipated per unit volume per radian of oscillation divided by the maximum strain energy per unit volume [^R0077].

# Key facts

### Definition and relation to other measures
- The loss factor is the ratio of energy dissipated per unit volume per radian of oscillation to the maximum strain energy per unit volume [^R0077][^R0077].
- For small damping, the loss factor is approximately twice the damping ratio, eta ≈ 2*zeta [^R0077].

### Formulation
- In the frequency domain the elastic constitutive matrix is multiplied by (1 + j*eta_s); the scalar loss factor eta_s introduces the damping [^R0077].
- For a linear elastic material with isotropic loss factor, the effect equals multiplying Young's modulus by (1 + j times loss factor) [^R0077].
- For a nonlinear elastic material the complex factor applies to the tangential stiffness [^R0077].
- For hyperelastic materials the loss factor appears as a multiplier in the strain energy density and hence in the second Piola-Kirchhoff stress [^R0077].
- The isotropic loss factor eta_s acts on all entries of the elastic constitutive matrix and can be used for isotropic, orthotropic and anisotropic materials [^R0077].

### Material forms
- Isotropic, anisotropic and orthotropic loss factor damping are available forms [^R0077][^R0077].
- Anisotropic loss factor damping uses a symmetric 6-by-6 loss factor matrix [^R0077].
- Orthotropic loss factor damping uses three Young's modulus loss factors and three shear modulus loss factors [^R0077]; the loss factor can be a matrix with one entry per normal and shear elastic modulus component rather than a single scalar [^R0077].
- Individual loss factors can be assigned to each entry of the constitutive matrix, or to each component of Young's and shear moduli for orthotropic materials [^R0077].

### Scope and comparison
- Loss factor damping is frequency independent, which matches measured material damping better than Rayleigh damping over a wide frequency range [^R0077][^R0077].
- Loss factor damping applies only in frequency domain studies and uses a complex constitutive matrix [^R0077][^R0077].

# Equations
- $D_c = (1 + j\eta_s) D$, where $D_c$ is the complex elastic constitutive matrix, $D$ the real elastic constitutive matrix, $\eta_s$ the structural (isotropic) loss factor, and $j$ the imaginary unit [^R0077][^R0077].
- $\eta = \frac{1}{2\pi}\frac{Q_h}{W_h}$, where $\eta$ is the loss factor, $Q_h$ the energy lost per cycle, and $W_h$ the maximum potential energy stored per cycle [^R0077].
- $E_m^c = (1 + j\eta_{E,m}) E_m$, where $E_m^c$ is the complex Young's modulus in direction $m$, $E_m$ the real Young's modulus, and $\eta_{E,m}$ its loss factor [^R0077].

# Related concepts

- [rayleigh damping](/rate_temperature/rayleigh-damping.md)
- [viscous damping](/rate_temperature/viscous-damping.md)
- [damping ratio](/rate_temperature/damping-ratio.md)
- [damping](/rate_temperature/damping.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 121, 122, 124, 373, 374, 487, 488, 489, 490
