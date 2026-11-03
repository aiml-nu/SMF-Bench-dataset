---
type: Property
title: tangent modulus
description: The tangent modulus is the slope of the plastic part of the uniaxial stress-strain curve, varying with strain and reflecting hardening rather than elastic stiffness.
tags:
- tangent modulus
- hardening
- stress-strain
- plasticity
- temperature
- ramberg-osgood
sources:
- id: R0212
  resource: /references/R0212.md
  title: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100)
- id: R0316
  resource: /references/R0316.md
  title: Wrinkling of Curved Thin Sheet Metal
- id: R0376
  resource: /references/R0376.md
  title: 'MMSM 1 - Handout: Plasticity and Hardening'
- id: R0377
  resource: /references/R0377.md
  title: Strain Hardening (Plasticity course notes)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The tangent modulus E_t is the slope of the uniaxial stress-strain curve at the current stress level, typically beyond the proportional limit. It is not a single constant: it varies with strain and describes material hardening rather than elastic stiffness, so the name "modulus" is considered misleading. [^R0316][^R0376][^R0377]

# Key facts

### Definition and behaviour
- The tangent modulus is the slope of the uniaxial stress-strain curve at the current stress level. [^R0316]
- It varies with strain and reflects material hardening. [^R0376]
- Although named a modulus, it indicates hardening, not elastic stiffness, so the term is misleading. [^R0376]
- For a strain-hardening metal the tangent modulus is positive and typically much lower than Young's modulus (E_t much less than E). [^R0377]
- It is expressed as a function of the current yield strength to avoid confusion with the applied stress symbol. [^R0377]

### Temperature dependence
- For S960MC the tangent modulus falls from about 202000 MPa at room temperature to about 11000 MPa at 800 °C, then reads about 181600 MPa at 900 °C, which the authors note as an anomaly. [^R0212]
- For S1100 the tangent modulus falls from about 194000 MPa at room temperature to about 42700 MPa at 900 °C, with irregular values in between. [^R0212]
- The authors attribute the decrease in tangent modulus to thermal expansion, thermal defects such as dislocations and vacancies, and phase transformations, with no single cause dominant. [^R0212]

# Equations
- Slope definition: $d\sigma = E_t\,d\varepsilon$, where $E_t$ is the tangent modulus, $\sigma$ the stress and $\varepsilon$ the strain. [^R0377]
- Ramberg-Osgood tangent modulus: $E_t = \left(\frac{d\varepsilon}{d\sigma}\right)^{-1} = \left(\frac{1}{E} + \frac{0.002\,n}{\sigma_y}\left(\frac{\sigma}{\sigma_y}\right)^{n-1}\right)^{-1}$, where $E$ is the initial elastic modulus, $\sigma$ the stress, $\sigma_y$ the yield strength and $n$ the Ramberg-Osgood exponent. [^R0376]

# Practical guidance
- Do not treat the tangent modulus as elastic stiffness; it indicates hardening and should be evaluated at the current stress or strain level. [^R0376][^R0316]

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [tensile test at elevated temperature](/testing_characterisation/tensile-test-at-elevated-temperature.md)
- [thermal softening](/rate_temperature/thermal-softening.md)
- [flow theory of plasticity](/plasticity/flow-theory-of-plasticity.md)
- [ramberg-osgood equation](/plasticity/ramberg-osgood-equation.md)
- [modulus of elasticity](/plasticity/modulus-of-elasticity.md)
- [elastic isotropic hardening model](/hardening_microstructure/elastic-isotropic-hardening-model.md)

[^R0212]: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100) (2023), p. 43, 45, 46, 47, 58
[^R0316]: Wrinkling of Curved Thin Sheet Metal (1985), p. 6
[^R0376]: MMSM 1 - Handout: Plasticity and Hardening (), p. 1, 2
[^R0377]: Strain Hardening (Plasticity course notes) (2014), p. 4
