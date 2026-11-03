---
type: Phenomenon
title: thermal strain
description: Inelastic strain produced by temperature change through thermal expansion, treated as an initial strain; restrained components develop stress.
tags:
- thermal strain
- thermal expansion
- initial strain
- thermoelasticity
- restraint stress
- anisotropy
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0118
  resource: /references/R0118.md
  title: Plane stress and plane strain (Chapter 4)
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Thermal strain is the inelastic strain caused by a temperature change through thermal expansion, and it is treated like an initial strain. It acts as a stress-independent strain in elastic analysis. If a restrained component cannot expand freely during heating, stress develops that can exceed yield.

# Key facts

### Classification and isotropic behaviour
- Thermal strain is an inelastic strain contribution; for isotropic volume change the order of inelastic contributions does not matter [^R0077].
- For an isotropic material heated by Δθ with expansion coefficient α, the initial strain has equal normal components αΔθ and no shear component [^R0118].
- For a linear thermoelastic material the entropy uses the thermal expansion coefficient tensor α; for isotropic material it reduces to α times the trace of stress [^R0077].

### Anisotropic behaviour
- For anisotropic materials with direction-dependent expansion, thermal strains are found in principal thermal directions and must be transformed to global coordinates, where shear strain generally becomes nonzero [^R0118].

### Restraint and stress
- Free thermal expansion of a 316 SS weld gauge section during heatup to 300 °C was about 0.53% strain [^R0364].
- If a reactor component with a 316 SS weld is restrained against this 0.53% thermal strain, substantial stress beyond yield can develop [^R0364].

# Equations
- Isotropic thermal initial strain: $\varepsilon_0=\alpha\Delta\theta[1\ 1\ 0]^T$, where $\alpha$ is the expansion coefficient and $\Delta\theta$ the temperature rise [^R0118].
- Initial out-of-plane thermal strain in plane strain: $\varepsilon_{z0}=(1+\nu)\alpha\Delta\theta$, where $\nu$ is Poisson's ratio [^R0118].
- Measured free thermal strain of 316 SS weld gauge section heated from room temperature to 300 °C at zero stress: $\varepsilon_{th}\approx 0.53\%$ at 300 °C [^R0364].
- Heat balance in thermoelasticity: $\rho C_p \frac{\partial T}{\partial t} + T\frac{\partial S_{elast}}{\partial t} + \nabla\cdot(k\nabla T) = Q_h$, where $\rho C_p$ is volumetric heat capacity, $k$ thermal conductivity, $Q_h$ heat source [^R0077].

# Practical guidance
- Restrained components heated through thermal expansion should be assessed for stress that can exceed yield, since free thermal strain of the order of 0.53% at 300 °C was measured for 316 SS weld gauge sections [^R0364].

# Related concepts

- [initial stress and strain](/process_design_simulation/initial-stress-and-strain.md)
- [multiplicative decomposition](/plasticity/multiplicative-decomposition.md)
- [plane strain](/plasticity/plane-strain.md)
- [plane stress](/plasticity/plane-stress.md)
- [coefficient of thermal expansion](/rate_temperature/coefficient-of-thermal-expansion.md)
- [elastic limit](/plasticity/elastic-limit.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 213, 214, 243
[^R0118]: Plane stress and plane strain (Chapter 4) (2000), p. 8, 9
[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 66, 68
