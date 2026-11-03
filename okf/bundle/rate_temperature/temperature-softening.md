---
type: Phenomenon
title: temperature softening
description: Decrease of flow stress and apparent work hardening with rising temperature, including softening from temperature rise caused by plastic work.
tags:
- temperature softening
- flow stress
- hcp metals
- titanium
- thermal softening
- work hardening
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0375
  resource: /references/R0375.md
  title: Deformation Twinning and High Strain Rate Deformation of HCP Metals - Paper Reviews
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Temperature softening is the reduction of flow stress as temperature rises. In HCP metals it is associated with a decrease in flow stress and apparent work hardening. It also arises when plastic work heats the material during deformation.

# Key facts
### HCP metals
- HCP metals soften with increasing temperature at low strain rates, associated with dislocation-interstitial and dislocation-dislocation interactions [^R0375].
- Apparent yield strength and apparent work hardening rate of titanium decrease with increasing temperature at high strain rates [^R0375].
- The strain hardening index n varies only weakly with temperature, while apparent strain hardening decreases strongly with temperature [^R0375].

### Plastic work heating
- In uni-axial tension single-element tests, temperature rise from plastic work produced thermal softening consistent with the temperature-dependent stress-strain curves [^R0043].
- A test at -50 C in the tension temperature series at 1/s did not match simulation, possibly because the test was neither isothermal nor adiabatic and would need a coupled thermal-mechanical solution [^R0043].

# Practical guidance
- For tests that are neither isothermal nor adiabatic, a coupled thermal-mechanical solution may be needed to match simulation [^R0043].

# Related concepts

- [taylor quinney coefficient](/hardening_microstructure/taylor-quinney-coefficient.md)
- [generalized yield surface](/plasticity/generalized-yield-surface.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [flow stress](/plasticity/flow-stress.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 104, 124
[^R0375]: Deformation Twinning and High Strain Rate Deformation of HCP Metals - Paper Reviews (), p. 16, 17, 19, 21
