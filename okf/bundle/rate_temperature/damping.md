---
type: Property
title: damping
description: Damping is the dissipation of vibrational energy in a structure or material, quantified by the loss tangent and modelled in dynamic analyses by damping ratios or Rayleigh coefficients.
tags:
- damping
- vibration
- energy dissipation
- loss tangent
- rayleigh damping
- modal analysis
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Damping is the internal or structural dissipation of energy in a vibrating system or material under cyclic loading. It reduces vibration and noise amplitude and is important for dynamic problems. Energy dissipation in a structure can come from material damping, boundary springs and dampers, and contact friction. [^R0011][^R0023][^R0077]

# Key facts

### Quantification
- Damping is quantified by the loss tangent tan delta = E''/E', derived from the phase lag between strain and stress. [^R0011]
- In a dynamic analysis, damping is usually an important structural property. [^R0077]

### Modelling in analysis
- Damping can be taken into account in eigenfrequency analysis. [^R0077]
- In Rayleigh damping the damping matrix is D = alpha M + beta K, with constant alpha and beta, which gives a diagonal damping matrix in modal coordinates. [^R0077]
- For general damping a damping ratio zeta_i can be assigned to each mode, giving modal damping diagonal entries 2 zeta_i omega_i. [^R0077]
- In the frequency domain the dissipated energy per cycle is computed in closed form. In stationary or time dependent studies it must be explicitly selected and accumulated. [^R0077]

### Energy dissipation mechanisms
- Mechanisms include material damping, viscoelasticity, plastic dissipation or creep, viscous damping in springs and joints, and friction in contact. [^R0077]

### Effects on vibration and noise
- Higher internal damping dissipates vibrational energy and reduces both vibration and noise levels, since noise is proportional to the square of vibration velocity. [^R0023]
- Damping can be introduced by modal damping features such as M-shaped grooves on brake disks, which mitigate noise. [^R0023]

### Material observations
- Damping in HCP cobalt with split-vacancy oxygen defects was compared with oxygen-free cobalt over 0.1-10 Hz and showed no significant difference between the samples. [^R0011]

# Equations
- $\tan\delta = \frac{E''}{E'}$, where $E'$ is the storage modulus, $E''$ the loss modulus and $\delta$ the phase lag between strain and stress. [^R0011]
- $E' = \frac{\varepsilon_0}{\sigma_0}\cos\delta$ and $E'' = \frac{\varepsilon_0}{\sigma_0}\sin\delta$, where $\varepsilon_0$ and $\sigma_0$ are the strain and stress amplitudes. [^R0011]
- $\text{noise} \propto v^{2}$, where $v$ is the vibration velocity; reducing vibration velocity by damping lowers noise. [^R0023]
- $D = \alpha M + \beta K$, the Rayleigh damping matrix, with $\alpha$ the mass-proportional and $\beta$ the stiffness-proportional coefficient. [^R0077]

# Practical guidance
- Introduce damping through modal damping features such as M-shaped grooves on brake disks to mitigate noise. [^R0023]

# Related concepts

- [eigenfrequency analysis](/process_design_simulation/eigenfrequency-analysis.md)
- [dynamic mechanical analysis](/testing_characterisation/dynamic-mechanical-analysis.md)
- [friction-induced noise](/tribology/friction-induced-noise.md)
- [mode-coupling](/springback_residual/mode-coupling.md)
- [brake squeal](/hardening_microstructure/brake-squeal.md)
- [viscoelastic material](/rate_temperature/viscoelastic-material.md)
- [modal superposition](/process_design_simulation/modal-superposition.md)
- [rayleigh damping](/rate_temperature/rayleigh-damping.md)
- [loss factor damping](/rate_temperature/loss-factor-damping.md)
- [viscous damping](/rate_temperature/viscous-damping.md)
- [friction](/tribology/friction.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 110, 111
[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 24
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 20, 50, 51, 372, 409
