---
type: Test Method
title: x-ray peak broadening
description: X-ray diffraction peak broadening analysis quantifies dislocation density, micro-strain and crystallite size in deformed and recovered metals by separating instrumental, size and strain contributions.
tags:
- x-ray diffraction
- peak broadening
- dislocation density
- micro-strain
- pseudo-voigt
- recovery
aliases:
- X-ray peak broadening
sources:
- id: R0110
  resource: /references/R0110.md
  title: Static Recovery of a Clad Aluminum Alloy After Cold Rolling
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
X-ray peak broadening analyses the widths of diffraction peaks to estimate micro-strain and dislocation density in deformed and recovered metal. Peaks from deformed metal broaden because of the elastic stored energy of dislocations, and deconvolution separates instrumental, size and strain contributions. The method gives statistical, grain-scale data that is more local than calorimetry.[^R0110]

# Key facts

### Origin of broadening
- Peak broadening arises from crystallite sizes below about a micrometre or from abundant lattice defects such as dislocations.[^R0110]
- Diffraction peaks from deformed metal are broadened by the elastic stored energy of dislocations.[^R0110]
- Size broadening is independent of diffraction order, while strain broadening increases with diffraction order.[^R0110]
- Anisotropic broadening appears as different evolution of the {220} and {311} peaks during recovery, reflecting orientation-dependent stored energy.[^R0110]

### Peak fitting and separation
- The Gaussian component of the pseudo-Voigt peak width corresponds to micro-strain or dislocation density, while the Lorentzian component relates to crystal size.[^R0110]
- In the reported study the Lorentzian (crystal size) contribution was negligible.[^R0110]
- Instrumental broadening is removed by measuring a fully recrystallized sample as the standard profile and subtracting it from the measured profile.[^R0110]

### Measurement setup
- Measurements used a Cu target, a graphite monochromator to remove K-beta, and Kalpha2 was removed by fitting.[^R0110]

### Reported values
- Dislocation density in the as-rolled AA6XXX core was 7.78e13 per m2 and in the inter-alloy region 4.58e13 per m2.[^R0110]
- After 205°C for 2 minutes these fell to 3.55e13 per m2 (core) and 3.32e13 per m2 (inter-alloy region).[^R0110]

# Equations
- Pseudo-Voigt peak: the measured width is split into a Gaussian part $\beta_G$, linked to micro-strain $\varepsilon$ and dislocation density $\rho$, and a Lorentzian part $\beta_L$, linked to crystal size $D$.[^R0110]

# Practical guidance
- Use a fully recrystallized sample of the same material as the instrumental standard profile and subtract it from the measured profile.[^R0110]
- Use a graphite monochromator to remove K-beta radiation and remove Kalpha2 by fitting.[^R0110]

# Related concepts

- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [static recovery](/hardening_microstructure/static-recovery.md)
- [cube texture](/hardening_microstructure/cube-texture.md)
- [modified Williamson-Hall analysis](/testing_characterisation/modified-williamson-hall-analysis.md)
- [recovery kinetics](/rate_temperature/recovery-kinetics.md)

[^R0110]: Static Recovery of a Clad Aluminum Alloy After Cold Rolling (2011), p. 38, 63, 91, 95, 110, 112
