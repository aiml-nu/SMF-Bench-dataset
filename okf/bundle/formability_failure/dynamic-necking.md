---
type: Phenomenon
title: dynamic necking
description: Dynamic necking is the localized tensile instability that forms in rapidly stretched ductile material, where its onset strain depends on strain rate, thermal and microstructural softening, inertia and stress multiaxiality.
tags:
- dynamic necking
- high strain rate
- localization
- inertia
- thermal softening
- sheet metal
sources:
- id: R0338
  resource: /references/R0338.md
  title: An analysis of microstructural and thermal softening effects in dynamic necking inception
- id: R0341
  resource: /references/R0341.md
  title: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dynamic necking is the localized tensile instability (neck) that forms in a rapidly stretched ductile bar or in thin sheets and plates under high strain rate stretching. Its inception strain depends on strain rate, microstructural softening and inertia. At high strain rates, inertia and stress multiaxiality determine the neck size and necking strain.

# Key facts

### Thermal and microstructural effects
- Dynamic necking is strongly affected by thermal effects, because deformation at high strain rates approaches adiabaticity, so thermal softening is a critical factor for localization [^R0338].
- At low loading rates (up to about 10^3 s^-1), necking strain is controlled by microstructural transformations (twinning and dynamic recrystallization) rather than thermal softening [^R0338].

### Loading rate and inertia
- At high loading rates (above about 2x10^3 s^-1), inertia delays necking and the necking strain rises sharply with loading rate, making thermal and microstructural differences negligible [^R0338].

### Neck modes and size
- At high strain rates, short necking modes are stabilised by stress multiaxiality and long necking modes by inertia, so intermediate modes grow and form multiple necks [^R0341].
- Finite element unit cell results show that the necking strain first decreases with cell length, reaches a minimum at a critical cell size of about 2.2 times the thickness, and then increases [^R0341].

### Tension-compression asymmetry
- Necking time is roughly the same regardless of tension-compression asymmetry, but necking strain and dissipated energy at necking are greater for materials with larger compressive flow stress [^R0341].

# Equations
- Necking strain is a function of loading rate and cell length; the critical cell size is about $L_c \approx 2.2\,t$, where $L_c$ is the critical unit cell length and $t$ is the sheet thickness [^R0341].

# Related concepts

- [dynamic recrystallization](/hardening_microstructure/dynamic-recrystallization.md)
- [twinning](/hardening_microstructure/twinning.md)
- [thermal softening](/rate_temperature/thermal-softening.md)
- [inertia](/rate_temperature/inertia.md)
- [necking strain](/formability_failure/necking-strain.md)
- [linear stability analysis](/formability_failure/linear-stability-analysis.md)
- [critical cell size](/formability_failure/critical-cell-size.md)
- [inertia effect](/formability_failure/inertia-effect.md)
- [stress multiaxiality](/formability_failure/stress-multiaxiality.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)

[^R0338]: An analysis of microstructural and thermal softening effects in dynamic necking inception (2015), p. 4, 23, 29, 32, 33
[^R0341]: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching (2020), p. 2, 3, 24
