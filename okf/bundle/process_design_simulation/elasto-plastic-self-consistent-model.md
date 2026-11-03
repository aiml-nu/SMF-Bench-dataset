---
type: Model
title: elasto-plastic self-consistent model
description: Mean-field polycrystal plasticity model (EPSC) that approximates grain interactions with the averaged polycrystal response, including backstress and dislocation-density hardening, applied to AA6016-T4 multi-strain-path behaviour.
tags:
- epsc
- polycrystal plasticity
- backstress
- dislocation density
- aa6016-t4
- strain path change
sources:
- id: R0283
  resource: /references/R0283.md
  title: 'Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The elasto-plastic self-consistent (EPSC) model is a mean-field polycrystal model that approximates grain interactions using the averaged polycrystalline response. It includes backstress and dislocation-density hardening and has been used to predict multi-strain-path behaviour of AA6016-T4 [^R0283]. It follows the Zecevic and Knezevic formulation [^R0283].

# Key facts

### Predictive performance
- With backstress included, the model predicted the uniaxial response after biaxial, plane-strain and uniaxial pre-straining of AA6016-T4 closely matching experiments [^R0283].

### Computational approach
- EPSC is computationally more efficient than crystal plasticity finite element or FFT models for complex strain paths [^R0283].
- EPSC approximates grain-to-grain interactions rather than resolving them explicitly [^R0283].

### Dislocation treatment
- The model does not distinguish SSDs from GNDs; all plastic-strain dislocations are treated as SSDs, so measured GND density is always lower than total dislocation content [^R0283].

### Limitations
- The model cannot predict the onset of plastic instability because localization at micro-defects is not captured; only uniform strains are compared [^R0283].

### Formulation
- Crystal level: Jaumann rate with Hooke's law [^R0283].
- Slip activation is governed by the slip system yield condition [^R0283].
- Slip resistance evolves through forest and debris dislocation terms [^R0283].

# Equations
- Jaumann stress rate relation: $\hat{\sigma}=\dot{\sigma}+\sigma W-W\sigma = L\dot{\varepsilon}$, where $\sigma$ is the Cauchy stress, $W$ the spin, $L$ the tangent stiffness and $\dot{\varepsilon}$ the strain rate [^R0283].
- Crystal plastic strain rate: $\dot{\varepsilon}^{pl,c}=\sum_s m^s\dot{\gamma}^s$, where $m^s$ is the Schmid tensor and $\dot{\gamma}^s$ the shear rate on slip system $s$ [^R0283].
- Schmid tensor: $m^s=\tfrac{1}{2}(b^s\otimes n^s+n^s\otimes b^s)$, where $b^s$ is the Burgers vector and $n^s$ the slip plane normal [^R0283].

# Practical guidance
- Use EPSC rather than crystal plasticity FE or FFT models when complex strain paths must be computed efficiently, accepting that grain interactions are approximated [^R0283].
- Do not use EPSC to predict the onset of necking or plastic instability, since only uniform strains are compared [^R0283].

# Related concepts

- [back stress](/hardening_microstructure/back-stress.md)
- [statistically stored dislocation](/hardening_microstructure/statistically-stored-dislocation.md)
- [geometrically necessary dislocation](/hardening_microstructure/geometrically-necessary-dislocation.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)

[^R0283]: Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling (2022), p. 1, 2, 4, 6, 7, 8
