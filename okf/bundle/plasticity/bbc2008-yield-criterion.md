---
type: Model
title: BBC2008 yield criterion
description: BBC2008 is a plane-stress anisotropic yield criterion of Comsa and Banabic for highly orthotropic sheet metals, available in 8- and 16-parameter forms.
tags:
- yield criterion
- anisotropy
- plane stress
- orthotropic
- bbc2008
- sheet metal
aliases:
- bbc 2008 yield criterion
- bbc2008 yield criterion
sources:
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
BBC2008 is a plane-stress yield criterion developed by Comsa and Banabic for highly orthotropic sheet metals. It is an expandable finite-series extension of BBC 2005 whose number of parameters is 8 times the summation limit s, so it can be fitted to more experimental data. It is commonly used with isotropic hardening and is available as 8-parameter (BBC2008-8p) and 16-parameter (BBC2008-16p) versions. [^R0389] [^R0407]

# Key facts

### Parameters and structure
- The number of material parameters is np = 8s, where s is the summation limit chosen so that 8s is at most the number of experimental anisotropy values ne. [^R0407]
- With fewer than eight experimental values, s is set to 1 and artificial constraints are added to fill the gap. [^R0407]
- BBC2008 with s=1 has 8 parameters, s=2 has 16, and s=3 has 24. [^R0407]
- s must be an integer to ensure convexity. [^R0407]
- The criterion reduces to the isotropic Barlat and Richmond 1987 form when all linear coefficients equal 1/2. [^R0407]

### Exponent
- Comsa and Banabic recommended exponent k equal to 4 for fcc materials and 3 for bcc materials. [^R0407]
- The exponent k is 3 for BCC alloys and 4 for FCC alloys. [^R0389]

### Calibration
- Material parameters are obtained by minimizing an error function over directional yield stresses and r-values. [^R0389]
- Conventional calibration uses uniaxial tensile tests at 0 to 90 degrees from the rolling direction and biaxial tests (hydraulic bulging and thickness compression). [^R0407]
- BBC2008 has also been calibrated to crystal plasticity virtual experiments. In an adaptive hierarchical model, the BBC2008p16 yield locus was recalibrated during the simulation using crystal plasticity data reflecting updated texture. [^R0407]

### Performance
- For AA2090, BBC2008-16p gave the best r-coefficient predictions and the correct number of ears. [^R0389]
- For AA5042-H2 the 16-parameter version gave the best r-value and ear predictions; BBC2008-8p predicted only four ears versus eight for BBC2008-16p. [^R0389] [^R0407]
- In the side-wall wrinkling benchmark, BBC2008-8p and BBC2008-16p underestimated the punch force. [^R0389]
- In cylindrical cup drawing, both BBC2008 versions gave wrinkle amplitudes generally similar to the von Mises models. [^R0389]

# Equations
- Yield surface form: $F=\sigma-\sigma_Y(\epsilon^p)=0$, where $\sigma$ is the equivalent stress and $\sigma_Y$ is the yield stress as a function of effective plastic strain $\epsilon^p$. [^R0389]
- Equivalent stress of BBC2008: $\bar{\sigma}=\left[w^{-1}\sum_{i=1}^{s}\{w_{i-1}P^{(i)}+w_{s-1}Q^{(i)}\}\right]^{1/2k}$ with $w=(3/2)^{1/s}$, where $s$ is the integer summation limit, $k$ is the exponent, and $P^{(i)}$, $Q^{(i)}$ are built from the linear stress combinations $L^{(i)}$, $M^{(i)}$, $N^{(i)}$. [^R0407]
- Series form: $\sum_{i=1}^{s}\left\{ w^{i-1}\left[ (L^{(i)}+M^{(i)})^{2k}+(L^{(i)}-M^{(i)})^{2k}\right]+w^{s-i}\left[(M^{(i)}+N^{(i)})^{2k}+(M^{(i)}-N^{(i)})^{2k}\right]\right\}$ with $w=(3/2)^{1/s}>1$. [^R0407]

# Practical guidance
- Use s such that 8s does not exceed the number of experimental anisotropy values; use s=1 with artificial constraints when fewer than eight values are available. [^R0407]
- Choose k=4 for fcc and k=3 for bcc materials. [^R0407] [^R0389]
- The 16-parameter version was the better choice for ear and r-value prediction in the cited cases, but both versions underestimated punch force in side-wall wrinkling. [^R0389] [^R0407]

# Related concepts

- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [yield locus](/plasticity/yield-locus.md)
- [lankford parameter](/plasticity/lankford-parameter.md)
- [earing](/quality_defects/earing.md)
- [BBC 2005 yield criterion](/plasticity/bbc-2005-yield-criterion.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [texture](/hardening_microstructure/texture.md)
- [hierarchical multi-scale model](/process_design_simulation/hierarchical-multi-scale-model.md)

[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 11, 12, 46, 48, 51, 62, 101
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 24, 25, 100, 113, 114
