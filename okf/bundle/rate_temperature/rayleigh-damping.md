---
type: Model
title: rayleigh damping
description: Rayleigh damping is a proportional damping model in which the damping matrix is a linear combination of the mass and stiffness matrices, controlled by two coefficients.
tags:
- rayleigh damping
- proportional damping
- damping matrix
- mass proportional
- stiffness proportional
- structural dynamics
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
Rayleigh damping is a proportional damping model in which the damping matrix is a linear combination of the mass and stiffness matrices, controlled by two coefficients. It is a numerically convenient way to represent total structural damping rather than a specific physical loss mechanism. Its parameters can be specified directly or derived from damping ratios at two frequencies. [^R0077]

# Key facts

### Definition and nature
- The damping matrix is c = alpha_M * m + beta_K * k, so damping is a fraction of mass and stiffness controlled by two coefficients [^R0077]
- Rayleigh damping is not tied to any single physical process; it accounts for the total damping of a structure [^R0077]
- Rayleigh damping was adopted because a damping matrix that is a linear combination of mass and stiffness matrices is numerically convenient, and it is not tied to a physical property [^R0077]
- The mass and stiffness damping parameters have no direct physical interpretation [^R0077]
- Rayleigh damping applies in both time domain and frequency domain studies [^R0077]
- Rayleigh damping is added to the virtual work equation rather than the constitutive relation, so stresses and strains remain in phase for a linear elastic material [^R0077]
- In multiphysics problems Rayleigh damping is a material property; entering identical parameters for all materials in a pure structural problem recovers the classical global definition [^R0077]

### Frequency dependence
- The equivalent damping ratio at a resonance is zeta = (1/2)(alpha_M/omega + beta_K*omega), so effective damping varies with frequency [^R0077]
- With alpha_M set to zero and only beta_K used, damping increases linearly with frequency; beta_K = zeta/(pi*f0) matches a known damping ratio zeta at frequency f0 [^R0077]
- Choosing alpha_M and beta_K from two target damping ratios at f1 and f2 with equal damping ratios produces damping lower between f1 and f2 than at the endpoints [^R0077]

### Limitations
- Rayleigh damping does not match measured material damping over a wide frequency range, because real material damping behaves more like frequency-independent friction than viscous damping, which grows linearly with frequency [^R0077]

### Usage in models
- The mass damping parameter alpha_dM is the mass proportional term of Rayleigh damping [^R0077]
- Point mass damping adds the mass-proportional term of Rayleigh damping to a point mass [^R0077]
- Rayleigh damping is described by two coefficients: a mass damping coefficient and a stiffness damping coefficient [^R0077]

# Equations
- Damping matrix: $c = \alpha_{dM} m + \beta_{dK} k$, where $c$ is the damping matrix, $m$ the mass matrix, $k$ the stiffness matrix, $\alpha_{dM}$ the mass damping coefficient and $\beta_{dK}$ the stiffness damping coefficient [^R0077]
- Equivalent damping ratio: $\zeta = \frac{1}{2}\left(\frac{\alpha_{dM}}{\omega} + \beta_{dK}\omega\right)$, where $\zeta$ is the damping ratio and $\omega$ the angular frequency [^R0077]
- Mass damping parameter from damping ratios: $\alpha_{dM} = \frac{4\pi f_1 f_2 (\zeta_1 f_2 - \zeta_2 f_1)}{f_2^2 - f_1^2}$, where $\zeta_1, \zeta_2$ are damping ratios at frequencies $f_1, f_2$ [^R0077]
- Stiffness damping parameter from damping ratios: $\beta_{dK} = \frac{\zeta_2 f_2 - \zeta_1 f_1}{\pi (f_2^2 - f_1^2)}$, where $\zeta_1, \zeta_2$ are damping ratios at frequencies $f_1, f_2$ [^R0077]

# Practical guidance
- Derive alpha_dM and beta_dK from two target damping ratios zeta1 and zeta2 at frequencies f1 and f2 when a two-point calibration is desired [^R0077]
- Use beta_dK alone (alpha_dM = 0) when damping should increase linearly with frequency, setting beta_dK = zeta/(pi*f0) for a known ratio zeta at f0 [^R0077]
- Do not rely on Rayleigh damping to reproduce measured material damping over a wide frequency range [^R0077]

# Related concepts

- [loss factor damping](/rate_temperature/loss-factor-damping.md)
- [viscous damping](/rate_temperature/viscous-damping.md)
- [point mass](/process_design_simulation/point-mass.md)
- [damping ratio](/rate_temperature/damping-ratio.md)
- [damping](/rate_temperature/damping.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 122, 123, 124, 372, 373, 487, 488, 491, 653, 817
