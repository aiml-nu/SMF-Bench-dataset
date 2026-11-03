---
type: Phenomenon
title: thermal softening
description: Reduction of flow stress caused by temperature rise from plastic work heating, which can promote shear localisation but has a minor effect on necking in some analyses.
tags:
- thermal softening
- adiabatic heating
- shear localisation
- flow stress
- necking
- temperature sensitivity
sources:
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0338
  resource: /references/R0338.md
  title: An analysis of microstructural and thermal softening effects in dynamic necking inception
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Thermal softening is the reduction of flow stress as temperature rises due to heating from plastic work. Under adiabatic conditions this heating can be significant and can trigger shear localisation. In some analyses its effect on tensile localisation is minor.

# Key facts

### Heating from plastic work
- Temperature rise from plastic work depends on strain rate, material properties and specimen size, and can be estimated in the adiabatic limit [^R0050].
- Stored energy of cold work reduces the fraction of plastic work converted to heat and so affects the temperature increase [^R0050].

### Role in failure
- Thermal softening is likely a key factor in shear-dominated failures at low to moderate strain rates in less ductile metals [^R0050].
- For tensile localisation, one analysis finds thermal softening has a minor effect [^R0338].

### Modelling and sensitivity
- The temperature dependence is modelled as linear, with a temperature sensitivity parameter alpha of about 10^-4 K^-1 for the titanium alloy [^R0338].
- Increasing alpha from 0 to 8 alpha* shifts stress saturation to lower strains but changes the critical perturbation growth only slightly, so thermal softening acts as a minor destabilizing factor for necking [^R0338].

# Equations
- $p(T) = 1 - \alpha \Delta T$ [^R0338], where $p(T)$ is the temperature factor scaling yield stress, $\alpha$ is the temperature sensitivity (K$^{-1}$), and $\Delta T = T - T_0$ is the temperature rise above the initial temperature.

# Practical guidance
- Thermal softening should be considered as a likely factor in shear-dominated failure of less ductile metals at low to moderate strain rates [^R0050].

# Related concepts

- [shear failure](/formability_failure/shear-failure.md)
- [shear band](/formability_failure/shear-band.md)
- [stored energy of cold work](/hardening_microstructure/stored-energy-of-cold-work.md)
- [adiabatic shear band](/formability_failure/adiabatic-shear-band.md)
- [yield stress](/plasticity/yield-stress.md)
- [taylor quinney coefficient](/hardening_microstructure/taylor-quinney-coefficient.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 36
[^R0338]: An analysis of microstructural and thermal softening effects in dynamic necking inception (2015), p. 6, 8, 26, 27, 28
