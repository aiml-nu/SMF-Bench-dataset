---
type: Phenomenon
title: deformation heating
description: Heating of sheet metal caused by conversion of plastic work into heat during deformation, which softens the material and promotes strain localization.
tags:
- thermal
- plastic work
- temperature rise
- strain localization
- adiabatic heating
- tensile test
sources:
- id: R0579
  resource: /references/R0579.md
  title: 'Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deformation heating is the temperature rise of metal caused by the conversion of plastic deformation work into heat. Most of the plastic strain energy becomes heat, raising sheet temperature. The temperature rise softens the material and, in tensile tests, promotes strain localization in the neck.

# Key facts

### Energy conversion
- About 90 to 95 percent of plastic strain energy is converted to heat during metal deformation. [^R0579]
- The adiabatic heat generation rate is taken as a fraction of work converted to heat, about 0.9. [^R0579]

### Temperature rise
- Temperature rises of about 100 C were reported in sheet tensile tests at strain rates comparable to press forming. [^R0579]
- In the FEM study, the predicted temperature rise reached about 75 C at a strain rate of 0.1 per second after necking. [^R0579]
- For IF steel, the adiabatic temperature rise at strain 0.2 was calculated as about 17.9 C, lowering flow stress by about 2 percent. [^R0579]
- The reported values differ between the experimental tensile tests (about 100 C) and the FEM prediction (about 75 C) and the IF steel calculation (about 17.9 C); these are different conditions and are kept as reported. [^R0579]

### Localization and strain rate
- Temperature rise is largest in the neck where local strain is highest. [^R0579]
- The resulting temperature gradient softens the neck and enhances strain localization. [^R0579]
- At low strain rates, temperature variation is smaller because heat conduction homogenizes temperature. [^R0579]

# Equations
- Adiabatic temperature rise: $\rho C_p \Delta T = \int_0^{\varepsilon} \sigma\, d\varepsilon$, where $\rho$ is density, $C_p$ is heat capacity, $\sigma$ is flow stress, $\varepsilon$ is strain, and all plastic work is assumed to become heat. [^R0579]
- Heat generation rate per volume: $\dot{q} = \eta \sigma \dot{\varepsilon}$, where $\eta$ is the fraction of work converted to heat (about 0.9), $\sigma$ is flow stress, and $\dot{\varepsilon}$ is effective strain rate. [^R0579]

# Practical guidance
- Lower strain rates reduce temperature variation within the sheet because heat conduction homogenizes temperature. [^R0579]

# Related concepts

- [thermal softening](/rate_temperature/thermal-softening.md)
- [strain localization](/formability_failure/strain-localization.md)
- [tensile test](/testing_characterisation/tensile-test.md)

[^R0579]: Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 3, 4, 5, 7
