---
type: Model
title: hollomon equation
description: Empirical power-law relation sigma = K epsilon^n between true stress and true plastic strain used to describe strain hardening and flow curves beyond yield.
tags:
- flow curve
- strain hardening
- power law
- hollomon
- tensile test
- material model
aliases:
- Hollomon equation
sources:
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0212
  resource: /references/R0212.md
  title: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100)
- id: R0436
  resource: /references/R0436.md
  title: 'Hot stamping of boron steel sheets with tailored properties: A review'
- id: R0501
  resource: /references/R0501.md
  title: An experimental study on the comparative assessment of hydraulic bulge test analysis methods
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Hollomon equation is an empirical power-law relation between true stress and true plastic strain, used to describe flow behaviour beyond yield up to maximum load. It is widely used to predict tensile behaviour of metals and alloys. Its coefficients are fitted from tensile data [^R0212][^R0128].

# Key facts

### Model and parameters
- The model needs only two parameters, n and k, and assumes stress is proportional to strain raised to power n, multiplied by constant k [^R0212].
- K is the strength coefficient (stress at strain 1) and n is the strain hardening exponent [^R0128].
- n indicates how fast the material hardens during plastic deformation; a high n gives a greater strain hardening rate, allowing more deformation before instability [^R0212].
- In one thesis, n and k were obtained from the slope and intercept of a natural-log plot of true plastic stress versus true plastic strain [^R0212].

### Reported coefficient values
- Annealed 1005 steel: n = 0.26, K = 530 MPa; annealed copper: n = 0.54, K = 320 MPa; quenched and tempered 1060 steel: n = 0.10, K = 1570 MPa [^R0128].
- AA5754 at room temperature: K about 443 to 506 MPa and n about 0.32 to 0.57, depending on the analysis combination; AISI 201 at room temperature: K about 1804 to 2045 MPa [^R0501].

### Application and limits
- Applied to S960MC and S1100 at temperatures from room temperature to 900 °C, with K and n fitted from ln-ln plots of tensile data [^R0212].
- For S1100 the fit was better than for S960 at most temperatures, with higher R-squared values [^R0212].
- Fits deviated at higher temperatures, which the authors attribute to thermal softening and microstructural changes not included in the model [^R0212].
- The Hollomon equation fitted experimental stress-strain data of hot stamped boron steel but did not predict the strain at the onset of necking [^R0436].
- Bulge-test flow curves have been fitted with this power-law model for finite element use [^R0501].

# Equations
- $\sigma = K\varepsilon^{n}$, where $\sigma$ is true stress, $K$ is the strength coefficient, $\varepsilon$ is true (plastic) strain, and $n$ is the strain hardening exponent [^R0128][^R0212][^R0501].

# Practical guidance
- The authors suggest comparing the Hollomon model with Ludwik, Swift and Johnson-Cook models for predicting UHSS behaviour at high temperature [^R0212].

# Related concepts

- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [necking](/formability_failure/necking.md)
- [strength coefficient](/hardening_microstructure/strength-coefficient.md)
- [true stress](/plasticity/true-stress.md)
- [true strain](/plasticity/true-strain.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [true stress and true strain](/testing_characterisation/true-stress-and-true-strain.md)
- [coefficient of determination](/testing_characterisation/coefficient-of-determination.md)
- [Voce hardening law](/hardening_microstructure/voce-law.md)
- [flow curve](/hardening_microstructure/flow-curve.md)

[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 36
[^R0212]: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100) (2023), p. 7, 11, 12, 25, 26, 28, 47, 48, 52, 57, 59, 63, 65
[^R0436]: Hot stamping of boron steel sheets with tailored properties: A review (2016), p. 11
[^R0501]: An experimental study on the comparative assessment of hydraulic bulge test analysis methods (2011), p. 9, 10
