---
type: Property
title: true stress and strain
description: True stress and strain are instantaneous, logarithmic measures of deformation converted from engineering values, needed for forming analysis.
tags:
- true stress
- true strain
- engineering strain
- logarithmic strain
- stress conversion
- forming analysis
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
True (logarithmic) stress and strain describe deformation using the instantaneous cross-sectional area rather than the original area. They are obtained from engineering values by conversion formulas. They are needed for forming analysis because true values describe the actual cross-section change [^R0151][^R0403].

# Key facts

### Conversion
- True strain is the natural logarithm of one plus the engineering strain [^R0151][^R0403].
- True stress equals engineering stress multiplied by one plus engineering strain [^R0151][^R0403].
- The true stress conversion is stated as valid up to necking [^R0151].

### Behaviour in tension
- True stress is greater than engineering stress in tension because it uses the instantaneous area [^R0403].
- Worked example: for engineering strain 0.2 and engineering stress 13.85 MPa, the true stress is 16.62 MPa [^R0403].
- Worked example: for engineering strain 0.2, the true strain is 0.1823 [^R0403].

# Equations
- True strain from engineering strain: $\varepsilon_{tr}=\ln(1+\varepsilon_{en})$, where $\varepsilon_{tr}$ is true strain and $\varepsilon_{en}$ is engineering strain [^R0151].
- Equivalent form: $\varepsilon_{true}=\ln(1+\varepsilon_{eng})=\ln\frac{A_0}{A}$, where $A_0$ is the original area and $A$ is the instantaneous area [^R0403].
- True stress from engineering values: $\sigma_{tr}=\sigma_{en}(1+\varepsilon_{en})$, where $\sigma_{tr}$ is true stress and $\sigma_{en}$ is engineering stress [^R0151].
- Same relation written as $\sigma_{true}=\sigma_{eng}(1+\varepsilon_{eng})$ [^R0403].

# Related concepts

- [tensile test](/testing_characterisation/tensile-test.md)
- [hollomon power law](/hardening_microstructure/hollomon-power-law.md)
- [engineering stress](/plasticity/engineering-stress.md)
- [engineering stress and strain](/testing_characterisation/engineering-stress-and-strain.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 22
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 27, 28, 36
