---
type: Defect
title: sheet necking
description: Sheet necking is a localized thinning instability in thin sheet under tension, whose onset and growth depend on plane stress assumptions, the strain-hardening exponent, strain-rate sensitivity and the constitutive law.
tags:
- sheet necking
- localized necking
- plane stress
- strain hardening exponent
- strain-rate sensitivity
- forming limit
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet necking is a localized thinning instability in thin sheet under tension, which can lead to fracture under biaxial stretching. It is analysed using plane stress long-wavelength approximations and bifurcation or imperfection methods. For strain-rate sensitive materials the onset of necking is delayed substantially.[^R0455][^R0456]

# Key facts

### Predictive theory and experiment
- Hill's localized necking analysis based on rigid-plastic flow theory predicts necking only for principal strain states between uniaxial tension and plane strain.[^R0455][^R0456]
- Necking failures are observed experimentally in the biaxial tension range, where that theory predicts infinite ductility.[^R0455][^R0456]
- Classical rigid-plastic theory with normality predicts no localized necking in a uniform sheet under positive biaxial stretching, which conflicts with observed necking failures.[^R0455]
- Marciniak-Kuczynski imperfection analysis and Storen-Rice J2 deformation theory bifurcation analysis are two approaches to predicting necking in biaxial stretching; flow and deformation theories differ most when both principal in-plane strains are positive.[^R0456]

### Wavelength and validity of the long-wavelength approximation
- For a power law material, the long-wavelength (plane stress) approximation is accurate when the ratio of thickness-variation wavelength to average thickness exceeds about four; for shorter wavelengths it overestimates the growth rate of the thickness nonuniformity.[^R0455][^R0456]
- Between wavelength-to-thickness ratios of about 1 and 2, the growth factor for thickness nonuniformity is negative, so the relative size of the nonuniformity decays with deformation for n not equal to 1.[^R0455][^R0456]

### Strain-hardening exponent
- For a power law material, localization in the neck progresses when the strain hardening exponent n exceeds 2; for n below 2 the thickness nonuniformity at the neck minimum does not localize and the long-wavelength analysis becomes more accurate.[^R0455][^R0456]
- Stress and strain-rate distributions across a neck minimum depart from uniform for n not equal to 4; the effective stress and strain-rate are largest at the surface for n below 4 and at the midplane for n above 4.[^R0455]

### Strain-rate sensitivity and imperfections
- A small strain-rate sensitivity (strain-rate exponent m around 0.01 to 0.05, typical of common room-temperature sheet metals) can greatly increase the uniform limit strain, and the increase scales roughly with the square root of the hardening exponent for small m.[^R0455]
- For a time-independent material with zero initial imperfection, the limit strain approaches a finite value equal to the hardening exponent, but with strain-rate sensitivity it becomes unbounded as the imperfection goes to zero.[^R0455]

# Equations
- Pure power law strain-rate relation in simple tension: $\dot{\epsilon}=\alpha\sigma^{n}$, where $\sigma$ is true stress, $\dot{\epsilon}$ is natural strain-rate, $\alpha$ is a constant and $n$ is the strain-rate-sensitivity exponent.[^R0455]
- Rate of change of thickness of a material element in plane strain: $\dot{h}/h=-\dot{\epsilon}_{11}$, where $h$ is thickness and $\dot{\epsilon}_{11}$ is the in-plane strain rate.[^R0455]
- Asymptotic increase of the limit strain for small strain-rate exponent $m$: $\delta\epsilon_1^*\approx 2\sqrt{\ldots}\,\ln\left(\frac{4}{\xi}\right)$, where $\xi$ is the initial geometric imperfection; only part of the form is given in the source.[^R0455]
- Strain-rate sensitive power law used to model superplastic and power-law creep behaviour: $\dot{\varepsilon}=a\sigma^n$, with $a$ a constant and $n$ the exponent.[^R0456]

# Practical guidance
- Small strain-rate sensitivity should not be neglected when estimating necking limits, since it can greatly raise the uniform limit strain.[^R0455]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [Marciniak-Kuczynski analysis](/formability_failure/marciniak-kuczynski-analysis.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [hardening exponent](/hardening_microstructure/hardening-exponent.md)
- [imperfection sensitivity](/formability_failure/imperfection-sensitivity.md)
- [plane strain](/plasticity/plane-strain.md)
- [flow theory of plasticity](/plasticity/flow-theory-of-plasticity.md)
- [deformation theory of plasticity](/plasticity/deformation-theory-of-plasticity.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 118, 120, 122, 125, 128, 134, 259, 273, 274, 275, 276, 277
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 111, 112, 113, 115, 125, 127, 128
