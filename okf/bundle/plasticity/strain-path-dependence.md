---
type: Phenomenon
title: strain path dependence
description: Strain path dependence is the dependence of a metal's flow curve, hardening response and forming limit on the sequence and direction of prior deformation, not only on temperature and strain rate.
tags:
- strain path
- flow curve
- hardening
- pre-strain
- forming limit
- multi-step forming
sources:
- id: R0275
  resource: /references/R0275.md
  title: Strain path dependence of flow curves
- id: R0278
  resource: /references/R0278.md
  title: Innovative experimental setup for the investigation of material models with regard to strain hardening behavior
- id: R0279
  resource: /references/R0279.md
  title: 'The strain path dependence of plastic deformation response of AA5754: Experiment and modeling'
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strain path dependence describes how the sequence and direction of deformation modes change the subsequent mechanical response of sheet metal, beyond the effect of temperature and strain rate. Prior deformation direction, magnitude and distribution all matter. Abrupt strain path changes alter flow stress and hardening, and can shift the forming limit, which complicates multi-step forming.

# Key facts

### General dependence
- The flow curve of a metal depends on temperature, strain rate and strain path [^R0275][^R0278]
- Strain path dependence refers to how the direction of deformation affects the resulting mechanical properties of the metal [^R0278]
- It is also affected by the magnitude and distribution of deformation; non-uniform deformation can give a strain path significantly different from that of a uniformly deformed sheet [^R0278]
- Understanding it is critical for accurately predicting the mechanical properties of complex formed parts [^R0278]
- Many forming processes involve deflections of a plane strain path, so strain path effects matter in practice [^R0275]

### Flow stress and hardening after path change
- Abrupt changes in strain path alter the subsequent flow behaviour [^R0275]
- Changes that cause a flow stress drop or decrease in strain hardening are unfavourable because they may cause unstable flow, strain concentration and material failure [^R0275]
- In AA5754 pre-strained in balanced biaxial (BB) tension about 5 % and reloaded uniaxially along the rolling direction, the yield strength is higher than the flow stress reached during BB pre-straining [^R0279]
- The strain hardening rate after a path change at small strains is lower than the hardening rate during the BB pre-straining [^R0279]
- The response after a strain path change is governed by the competition between dynamic strain aging and dynamic recovery, which depends on the pre-strain amplitude [^R0279]

### Forming limits
- Each forming operation in a multi-step process changes the strain path to failure, shifting and reshaping the strain based FLC [^R0296]
- Prestrain has a drastic effect on the location and shape of the strain based FLC [^R0296]
- Because of this, strain based limits are hard to apply to multi-step forming [^R0296]

### Research coverage
- Most published work uses uniaxially pre-strained blanks followed by cross tensile, tensile, Nakajima or plane strain tests in different rolling directions; non-linear strain paths are much less studied [^R0278]

# Practical guidance
- Account for strain path effects when predicting properties of complex formed parts, since non-uniform deformation can change the effective strain path [^R0278]
- Avoid strain path changes that produce flow stress drops or reduced strain hardening, as these risk unstable flow and failure [^R0275]
- Recognise that strain based forming limits obtained from linear paths may not hold for multi-step forming, since prestrain reshapes the FLC [^R0296]

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [prestrain](/hardening_microstructure/prestrain.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [hollomon flow function](/plasticity/hollomon-flow-function.md)
- [anisotropic hardening](/hardening_microstructure/anisotropic-hardening.md)
- [dynamic strain aging](/rate_temperature/dynamic-strain-aging.md)
- [dynamic recovery](/hardening_microstructure/dynamic-recovery.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [latent hardening](/hardening_microstructure/latent-hardening.md)
- [yield strength](/plasticity/yield-strength.md)
- [strain based forming limit curve](/formability_failure/strain-based-forming-limit-curve.md)

[^R0275]: Strain path dependence of flow curves (1991), p. 2
[^R0278]: Innovative experimental setup for the investigation of material models with regard to strain hardening behavior (2023), p. 3
[^R0279]: The strain path dependence of plastic deformation response of AA5754: Experiment and modeling (2013), p. 1, 3, 5
[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 14, 15
