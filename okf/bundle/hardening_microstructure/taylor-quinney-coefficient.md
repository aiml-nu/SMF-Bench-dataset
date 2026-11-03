---
type: Property
title: taylor quinney coefficient
description: The Taylor-Quinney coefficient is the fraction of plastic work converted into heat, governing adiabatic temperature rise and stored energy.
tags:
- taylor-quinney coefficient
- plastic work
- heat generation
- stored energy
- adiabatic heating
- thermal softening
aliases:
- Taylor-Quinney coefficient
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0338
  resource: /references/R0338.md
  title: An analysis of microstructural and thermal softening effects in dynamic necking inception
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Taylor-Quinney coefficient is the fraction of plastic work that is converted into heat. It drives adiabatic temperature rise and thermal softening, and it is used in the energy balance and stored energy calculation [^R0043][^R0338].

# Key facts
- A Taylor-Quinney coefficient of 0.9 was used in the single-element tension and compression temperature studies [^R0043].
- For a titanium alloy the Taylor-Quinney coefficient is taken as 0.6 [^R0338].
- The stored energy is the fraction (1 - beta) of plastic work not dissipated as heat [^R0338].

# Equations
- Stored energy of cold work: $U = (1-f_{DRX}-f_{twins})(1-\beta)\int_0^{\bar\varepsilon^p}\bar\sigma\, d\bar\varepsilon^p$ [^R0338], where $U$ is the stored energy, $f_{DRX}$ is the dynamically recrystallized fraction, $f_{twins}$ is the twinned fraction, $\beta$ is the Taylor-Quinney coefficient, $\bar\sigma$ is the equivalent stress, and $\bar\varepsilon^p$ is the equivalent plastic strain.

# Related concepts

- [temperature softening](/rate_temperature/temperature-softening.md)
- [dynamic recrystallization](/hardening_microstructure/dynamic-recrystallization.md)
- [thermal softening](/rate_temperature/thermal-softening.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 104
[^R0338]: An analysis of microstructural and thermal softening effects in dynamic necking inception (2015), p. 7, 9
