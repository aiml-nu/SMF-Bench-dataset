---
type: Model
title: generalized yield surface
description: The generalized yield surface (GYS) is an isotropic, isochoric, pressure-insensitive elasto-plastic yield model with separate tension, compression and shear behaviour, rate and temperature dependence, and distortional hardening.
tags:
- yield surface
- plasticity
- distortional hardening
- tension-compression asymmetry
- rate dependence
- temperature dependence
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The generalized yield surface (GYS) is an isotropic, pressure-insensitive elasto-plastic yield model that uses J2 and J3 and is higher than quadratic in form. It is isochoric and captures tension-compression asymmetry together with stress-state dependent distortional hardening. Its tension, compression and shear behaviour is tabulated and depends on strain rate and temperature.

# Key facts

### Model basis and assumptions
- Assumptions include isotropic yielding and hardening, associated flow, isochoric plasticity and pressure insensitivity [^R0043].
- The model uses J2 and J3 in a higher-than-quadratic yield function [^R0043].

### Input data and dependence
- Tabulated uniaxial tension, uniaxial compression and pure-shear curves at different strain rates and temperatures are used to build the flow surface [^R0043].
- Tension, compression and shear plasticity are each made temperature- and strain-rate-dependent [^R0043].
- Strain rate is decomposed additively [^R0043].

### Hardening and asymmetry
- Distortional hardening lets the yield surface both expand and change shape, so the tension and compression yield ratio can change during a simulation [^R0043].
- Hardening parameters are updated individually each time step, so the yield surface can expand and distort rather than only expand self-similarly [^R0043].
- The effective stress depends on the plastic multiplier as well as the stress tensor, so tension yield can start higher than compression and later become lower [^R0043].

### Thermal effects
- The model includes adiabatic heating from plastic work and the resulting thermal softening [^R0043].

### Implementation and validation
- The model was implemented in the explicit finite element code LS-DYNA and demonstrated on Ti-6Al-4V, matching tension, compression and pure-shear force-displacement curves [^R0043].
- In LS-DYNA the GYS plasticity algorithm is coupled with the MAT224 stress-state-dependent failure model, using the same element erosion criteria [^R0043].

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [strength differential effect](/plasticity/strength-differential-effect.md)
- [johnson-cook model](/rate_temperature/johnson-cook-model.md)
- [adiabatic heating](/rate_temperature/adiabatic-heating.md)
- [thermal softening](/rate_temperature/thermal-softening.md)
- [plastic work](/hardening_microstructure/plastic-work.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [convexity condition](/plasticity/convexity-condition.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [temperature softening](/rate_temperature/temperature-softening.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 1, 5, 15, 20, 21, 100, 114, 115
