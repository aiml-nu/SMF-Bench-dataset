---
type: Model
title: CPB06ex2 yield criterion
description: CPB06ex2 is an anisotropic plane-stress yield criterion that applies two orthotropic linear transformations of the stress tensor to define an effective stress.
tags:
- yield criterion
- anisotropy
- orthotropic
- cpb06ex2
- sheet metal
- wrinkling
sources:
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
CPB06ex2 is an orthotropic yield criterion proposed by Plunkett et al. for materials without tension-compression asymmetry[^R0385]. It defines an effective stress from principal values of two transformed stress tensors built with symmetric orthotropic anisotropy coefficients[^R0385][^R0389]. In the thesis it is used with isotropic hardening for wrinkling simulation of AA5042-H2[^R0389].

# Key facts

### Formulation
- The criterion adds a second linear transformation to CPB06 to better represent anisotropy[^R0389].
- It uses two sets of symmetric orthotropic coefficients, Cij and C'ij, defining the transformed stress tensors, with C11 set equal to one without loss of generality[^R0389].
- The transformed tensors are built from the deviatoric stress and fourth-order anisotropy coefficient tensors[^R0385].
- For materials with equal tension and compression yield strength, the effective stress is a sum of powers of six transformed principal stress components[^R0389].

### Identification
- Anisotropy coefficients are identified by minimizing an error function over normalized directional flow stresses, Lankford ratios, biaxial flow stress and the biaxial r-value[^R0389].
- For AA5042-H2 the coefficients change with plastic work level, so the identified set is updated for different hardening stages (initial yielding, Wp = 27.85, 35.52 MPa)[^R0389].

### Performance in simulations
- In the side-wall wrinkling benchmark, CPB06ex2 gave the closest punch force curve to experiments among the models tested[^R0389].
- For AA5042-H2 it can predict more ears than Yld2000-2D[^R0389].
- In cylindrical cup flange wrinkling, CPB06ex2 predicted the largest wrinkle heights and the highest blank holding force needed to avoid wrinkling for a given cup height[^R0389].

# Equations
- Effective stress from transformed tensors (exact form reconstructed from garbled text, approximate): $\bar{\sigma}=\left(\sum_{i=1}^{3}\left(|\tilde{S}_i|^{a}+|\tilde{S}_i'|^{a}\right)\right)^{1/a}$, where $\tilde{S}_i$ and $\tilde{S}_i'$ are principal values of the transformed tensors and $a$ is the degree of homogeneity[^R0385].
- Transformed deviatoric stresses: $\tilde{s}=C:s$, $\tilde{s}'=C':s$, where $s$ is the deviatoric stress and $C$, $C'$ are anisotropy coefficient tensors[^R0385].
- Effective stress in the thesis form: $\sigma=\left(|\Sigma_1|^a+|\Sigma_2|^a+|\Sigma_3|^a+|\Sigma'_1|^a+|\Sigma'_2|^a+|\Sigma'_3|^a\right)^{1/a}$, where $\Sigma$ and $\Sigma'$ are transformed deviatoric principal stresses and $a$ is the homogeneity degree[^R0389].
- Yield stress at angle $\theta$ from the rolling direction: $\sigma_\theta = \sigma_Y^0 \left( \frac{\sum |\Phi|^a + \dots}{\sum |A|^a + \dots} \right)^{1/a}$, where $\Phi$ and $A$ are functions of the anisotropy coefficients, $a$ is the exponent and $\sigma_Y^0$ is the rolling-direction yield stress (the notes give this form with ellipsis, so it is incomplete)[^R0389].
- Identification error function: $F = \sum_i \eta_i (1-\tilde\sigma_i^{th}/\tilde\sigma_i^{data})^2 + \sum_j \gamma_j (1-r_j^{th}/r_j^{data})^2 + w(1-\sigma_b^{th}/\sigma_b^{data})^2$, where $\eta_i$, $\gamma_j$ and $w$ are weight factors[^R0389].

# Practical guidance
- Update the identified coefficient set for each hardening stage when modelling AA5042-H2, since the coefficients vary with plastic work[^R0389].

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [anisotropy](/plasticity/anisotropy.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [lankford parameter](/plasticity/lankford-parameter.md)
- [flange wrinkling](/quality_defects/flange-wrinkling.md)
- [earing](/quality_defects/earing.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)

[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 2
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 10, 24, 44, 45, 46, 47, 63, 84
