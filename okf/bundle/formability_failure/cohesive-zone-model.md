---
type: Model
title: cohesive zone model
description: Interface model using a traction-separation law to describe progressive loss of bonding across a potential crack or interface, adding finite interfacial strength to elastic analysis.
tags:
- cohesive zone model
- interface
- fracture mechanics
- traction-separation
- damage
- sheet metal forming
sources:
- id: R0012
  resource: /references/R0012.md
  title: Experimentally Validated Numerical Framework for Understanding and Predicting Microstructural Effects on Environment-Induced Cracking of Al-Mg Alloys
- id: R0021
  resource: /references/R0021.md
  title: Slip and wear at a corner with Coulomb friction and an interfacial strength
- id: R0075
  resource: /references/R0075.md
  title: Interface models coupling adhesion and friction
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A cohesive zone model is an interface model in which a traction-separation law describes the progressive loss of bonding across a potential crack or interface. It adds a finite interfacial strength to elastic analysis, which removes singularities and reduces sensitivity to local details. The approach was adapted from fracture mechanics to interfacial slip. It is mainly used for ductile crack progression under monotonic normal loading.[^R0075][^R0021]

# Key facts

### Origin and scope
- Cohesive zone models were the most widely used interface models for adhesion, and they originate from fracture mechanics work by Dugdale, Barenblatt and Needleman.[^R0075]
- Cohesive zone models were used in interfacial fracture to resolve unrealistic singular stresses while keeping fracture mechanics useful at larger scales.[^R0021]

### Assumptions and limitations
- Classical cohesive zone models generally assume that normal effects dominate, so friction is neglected and loading is taken as monotonic.[^R0075]
- Many cohesive zone models omit friction, and their normal force-gap curves are used to simulate ductile crack progression.[^R0075]
- Solutions of cohesive zone models for crack propagation with unknown crack direction are highly mesh-dependent.[^R0075]

### Element formulation and damage
- Cohesive elements model mechanical tractions driven by displacement jumps and transport driven by chemical potential jumps.[^R0012]
- Damage initiation uses a quadratic failure criterion, and damage evolution is described by a damage parameter D.[^R0012]
- A validated purely mechanical cohesive element and a validated chemo-mechanical cohesive element without trapping have been completed.[^R0012]

### Length scale
- A nominal mode-II fracture length is defined as the effective modulus times mode-II toughness divided by the square of shear strength. When this length is small compared to geometry, toughness controls; when it is large, cohesive strength controls.[^R0021]

# Equations

$\zeta_{II} = \bar{E}\,\Gamma_{II}/\hat{\tau}^{2}$ is the nominal mode-II fracture length[^R0021], where $\zeta_{II}$ is the nominal mode-II fracture length, $\bar{E}$ is the effective modulus, $\Gamma_{II}$ is the mode-II toughness, and $\hat{\tau}$ is the shear strength.

# Practical guidance
- Friction is neglected in many classical formulations, so the model is most directly applicable where normal effects dominate and loading is monotonic.[^R0075]

# Related concepts

- [grain boundary](/hardening_microstructure/grain-boundary.md)
- [hydrogen diffusion](/hardening_microstructure/hydrogen-diffusion.md)
- [hydrogen-assisted cracking](/formability_failure/hydrogen-assisted-cracking.md)
- [interfacial shear strength](/tribology/interfacial-shear-strength.md)
- [instantaneous cohesive length](/tribology/instantaneous-cohesive-length.md)
- [adhesion](/tribology/adhesion.md)
- [friction](/tribology/friction.md)

[^R0012]: Experimentally Validated Numerical Framework for Understanding and Predicting Microstructural Effects on Environment-Induced Cracking of Al-Mg Alloys (2020), p. 9, 10, 13
[^R0021]: Slip and wear at a corner with Coulomb friction and an interfacial strength (2015), p. 1, 3
[^R0075]: Interface models coupling adhesion and friction (2011), p. 2, 3, 9
