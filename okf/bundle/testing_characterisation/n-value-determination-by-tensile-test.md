---
type: Test Method
title: n-value determination by tensile test
description: Procedure for determining the strain hardening exponent n from a standard uniaxial tensile test using true stress and true strain regression.
tags:
- n value
- strain hardening
- tensile test
- true stress
- true strain
- regression
sources:
- id: R0369
  resource: /references/R0369.md
  title: Determination of Strain-hardening Exponent, n-value (Practical 5)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The n value is the strain hardening exponent obtained from a standard uniaxial tensile test. It is determined by recording load and extension, converting engineering quantities to true stress and true strain, and regressing log stress against log strain. The result describes how the material hardens over the chosen strain interval.

# Key facts

### Specimen and test conditions
- The original thickness of the reduced section must be measured to at least 0.0005 in and the width to at least 0.001 in [^R0369]
- Test speed should be between 0.05 and 0.50 in/in of reduced gauge length per minute and must not be changed over the strain interval used to measure n [^R0369]

### Data collection
- Load and displacement should be recorded at no fewer than five approximately equally spaced strain levels spanning the range of interest [^R0369]
- The upper strain bound should be at or slightly before maximum load [^R0369]
- The lower strain bound should be at yield strain or at the end of yield-point extension [^R0369]

### Data reduction and regression
- True stress is computed as S(1+e) and true strain as ln(1+e), where S is engineering stress and e is engineering strain [^R0369]
- n is found by linear regression of ln(true stress) against ln(true strain), and the standard error of the slope is also calculated [^R0369]
- At least five stress-strain pairs are used per strain interval [^R0369]

# Equations
- $\sigma_t = S(1+e)$: true stress, where $S$ is engineering stress and $e$ is engineering strain
- $\varepsilon = \ln(1+e)$: true strain, where $e$ is engineering strain
- The n value is the slope of the linear regression of $\ln\sigma_t$ against $\ln\varepsilon$ [^R0369]

# Practical guidance
- Measure the reduced-section thickness to at least 0.0005 in and width to at least 0.001 in [^R0369]
- Keep test speed within 0.05 to 0.50 in/in of reduced gauge length per minute, unchanged over the strain interval used [^R0369]
- Record at least five approximately equally spaced strain levels, bounded above at or slightly before maximum load and below at yield strain or end of yield-point extension [^R0369]
- Use at least five stress-strain pairs per strain interval and report the standard error of the slope along with n [^R0369]

# Related concepts

- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [extensometer](/testing_characterisation/extensometer.md)
- [true stress-strain curve](/hardening_microstructure/true-stress-strain-curve.md)

[^R0369]: Determination of Strain-hardening Exponent, n-value (Practical 5) (), p. 4, 5
