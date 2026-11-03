---
type: Phenomenon
title: plastic dissipation
description: Energy irreversibly dissipated per unit volume by plastic straining, computed from stress and plastic strain rate.
tags:
- plasticity
- energy
- dissipation
- von mises
- necking
- strain rate
sources:
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0341
  resource: /references/R0341.md
  title: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plastic dissipation is the energy per unit volume irreversibly dissipated by plastic deformation, computed as stress contracted with plastic strain rate. It is an order-one homogeneous function of the strain rate, so stresses can be obtained from it by differentiation. Regions with large equivalent strain rate dissipate most energy, while rigid-body regions dissipate essentially none. [^R0051][^R0077]

# Key facts

### Localisation and zones
- Elements with significant equivalent strain rate contribute heavily to plastic dissipation, while rigid-body motion regions contribute essentially zero. [^R0051]
- High dissipation zones identify where slip-lines and collapse mechanisms form. [^R0051]

### Material models
- For the von Mises criterion with associated flow, plastic dissipation per unit volume equals sigma_ij times strain-rate, which reduces to a multiple of the equivalent strain-rate. [^R0051]
- Plastic dissipation is order-one homogeneous in the strain-rate, so it is a strain-rate potential from which stresses are obtained by differentiation. [^R0051]
- For rate-independent plasticity, the dissipation density is obtained by integrating an extra variable in the flow rule. [^R0077]
- Under incompressible plane strain stretching, the plastic dissipation of asymmetric materials depends on the sign of the principal plastic strain rates and differs from that of von Mises materials. [^R0341]

### Necking
- Energy per unit volume dissipated up to necking is obtained by integrating equivalent stress over equivalent strain; larger dissipation delays necking energy-wise. [^R0341]

# Equations
- Plastic dissipation per unit volume: $D_p=\sigma_{ij}\dot\varepsilon^p_{ij}=\sqrt{4/3}\,\sigma_0\,\dot{\bar\varepsilon}$, where $\sigma_0$ is the uniaxial yield stress and $\dot{\bar\varepsilon}$ the equivalent strain rate. [^R0051]
- Plastic dissipation rate density: $\dot W_p=\sigma:\dot\varepsilon^p$, where $\sigma$ is the Cauchy stress and $\dot\varepsilon^p$ the plastic strain rate. [^R0077]
- Energy dissipated per unit volume up to necking: $E^{neck}=\int_0^{\bar\varepsilon^{neck}}\bar\sigma\,d\bar\varepsilon^p$, where $\bar\sigma$ is the equivalent stress and $\bar\varepsilon^p$ the equivalent plastic strain. [^R0341]

# Practical guidance
- Use high-dissipation zones of a deformation field to locate slip-lines and collapse mechanisms. [^R0051]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [adaptive refinement](/process_design_simulation/adaptive-refinement.md)
- [slip line](/plasticity/slip-line.md)
- [principle of maximum plastic dissipation](/plasticity/principle-of-maximum-plastic-dissipation.md)
- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [dynamic necking](/formability_failure/dynamic-necking.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 42, 43, 52, 171, 178
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 311
[^R0341]: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching (2020), p. 10, 11, 24
