---
type: Operation
title: eigenfrequency analysis
description: Eigenfrequency analysis computes the damped or undamped natural frequencies and mode shapes of a structure, i.e. its free vibration behaviour.
tags:
- modal analysis
- eigenfrequency
- natural frequency
- mode shape
- damping
- prestress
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
An eigenfrequency analysis finds the damped or undamped eigenfrequencies and mode shapes of a structure, sometimes called free vibration [^R0077]. It is a modal study that computes the natural frequencies and mode shapes of a structure [^R0077]. When damping is included, the eigenvalues become complex [^R0077][^R0077]. Pre-stress effects and damping can both be included in the analysis [^R0077].

# Key facts

### General
- Eigenfrequency analysis gives damped or undamped eigenfrequencies and mode shapes, sometimes called free vibration [^R0077].
- Pre-stress effects and damping can be included in an eigenfrequency analysis [^R0077].

### Mode shapes
- Eigenmode shapes (eigenvectors) have physical significance only in shape, not size, so they can be scaled arbitrarily [^R0077].
- Mass matrix scaling is required if mass participation factors are needed [^R0077].

### Damping
- With damping included, eigenfrequencies become complex: the real part is the actual frequency and the imaginary part represents damping [^R0077].
- The ratio of imaginary to real part gives the relative damping of the mode [^R0077].
- Rayleigh damping and loss factor damping give real-valued eigenmodes [^R0077].

### Prestress
- A prestressed eigenfrequency study accounts for stress stiffening, which shifts natural frequencies in a loaded structure [^R0077].

# Equations
- Relation between eigenfrequency and eigenvalue: $f = -\frac{\lambda}{2\pi i}$, where $f$ is the eigenfrequency, $\lambda$ is the eigenvalue and $i$ is the imaginary unit [^R0077].
- Relative damping ratio of mode $i$: $\zeta_i = \frac{\operatorname{imag}(\omega_i)}{\operatorname{real}(\omega_i)}$, where $\omega_i$ is the complex eigenfrequency of mode $i$ [^R0077].

# Practical guidance
- Scale mass matrix when mass participation factors are needed, since eigenmode shapes can otherwise be scaled arbitrarily [^R0077].

# Related concepts

- [damping](/rate_temperature/damping.md)
- [prestressed structure](/process_design_simulation/prestressed-structure.md)
- [mass participation factor](/process_design_simulation/mass-participation-factor.md)
- [rigid body mode](/process_design_simulation/rigid-body-mode.md)
- [modal superposition](/process_design_simulation/modal-superposition.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 20, 37, 39
