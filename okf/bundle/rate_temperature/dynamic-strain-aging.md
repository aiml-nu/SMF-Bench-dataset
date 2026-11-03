---
type: Phenomenon
title: dynamic strain aging
description: Dynamic strain aging is the interaction of mobile dislocations with solute atoms during deformation, producing serrated flow, negative strain rate sensitivity and changes in strength, ductility and Bauschinger behaviour.
tags:
- dynamic strain aging
- serrated flow
- portevin-le chatelier
- strain rate sensitivity
- solute pinning
- dislocations
sources:
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0067
  resource: /references/R0067.md
  title: Bauschinger effect during alternating deformation
- id: R0279
  resource: /references/R0279.md
  title: 'The strain path dependence of plastic deformation response of AA5754: Experiment and modeling'
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dynamic strain aging is the interaction of mobile dislocations with dissolved solute atoms (interstitial or substitutional) during deformation, where solutes pin or drag dislocations. It produces serrated (Portevin-Le Chatelier) flow and negative strain rate sensitivity at intermediate temperatures. The effect is linked to a minimum in ductility and toughness over a temperature range.[^R0451][^R0279][^R0050]

# Key facts

### Serrated flow and instability
- Dynamic strain aging causes serrations (load drops) in the stress-strain curve; in alloy 718 it occurs between about 300 and 800 °C.[^R0451]
- Serrated flow leads to inhomogeneous deformation, negative strain rate sensitivity, material instability and flow limitation at intermediate forming temperatures.[^R0451]
- Jerky dislocation motion under solute atmospheres with negative strain rate sensitivity promotes deformation localization, lowering ductility and hardening rate of pre-strained samples.[^R0279]
- In materials exhibiting dynamic strain aging a minimum in ductility and toughness has been established.[^R0050]

### Serration types
- Serrations are classified as A, B, C, D and E types depending on temperature and strain rate; A and B are locking serrations, while C-type serrations (stress drops below the mean flow level) arise at higher temperatures and lower strain rates.[^R0451]
- In alloy 718 tested at 6.5e-3 1/s and similar rates, A-type serrations occur at low temperatures and B- and C-type at higher temperatures.[^R0451]
- C-type serrations are generally due to substitutional solute (Nb) diffusion, while A and B involve interstitial solutes.[^R0451]
- Serrations disappear at 900 °C and above and after precipitation at grain boundaries depletes solutes.[^R0451]
- The critical strain for serrations shows normal behaviour (decreasing with temperature) and inverse behaviour at higher temperatures, with the transition near 500 °C.[^R0451]

### Strength and Bauschinger effect
- In AA5754 (Mg solute), dynamic strain aging increases yield strength, produces serrated flow stress and gives negative strain rate sensitivity, so the material is stronger at lower strain rate.[^R0279]
- Dynamic strain aging reduces the Bauschinger effect.[^R0067]
- Dynamic strain aging dominates the uniaxial response after balanced biaxial pre-straining below about 10 %, causing an overshoot in yield stress on reloading.[^R0279]
- Strain aging raises yield strength most in ferrite-bainite steel when prestrained in compression then tension; it is more pronounced in ferrite-bainite than in ferrite-pearlite structures.[^R0067]

### Steel behaviour
- Low-carbon pipe steel 06G2FB is prone to strain aging under both static and dynamic loading; strain aging reduces the strain hardening exponent in static tension.[^R0067]

# Practical guidance
- Forming at intermediate temperatures where serrated flow occurs should be avoided because it causes inhomogeneous deformation and flow limitation.[^R0451]
- Serrations disappear at 900 °C and above, and precipitation at grain boundaries depletes solutes, reducing the effect.[^R0451]

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [ductility](/formability_failure/ductility.md)
- [fracture toughness](/formability_failure/fracture-toughness.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [dislocation](/hardening_microstructure/dislocation.md)
- [temperature effect on bauschinger effect](/rate_temperature/temperature-effect-on-bauschinger-effect.md)
- [solute drag](/hardening_microstructure/solute-drag.md)
- [yield strength](/plasticity/yield-strength.md)
- [strain path dependence](/plasticity/strain-path-dependence.md)
- [serrated yielding](/rate_temperature/serrated-yielding.md)
- [precipitation hardening](/hardening_microstructure/precipitation-hardening.md)
- [formability](/formability_failure/formability.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 72, 73
[^R0067]: Bauschinger effect during alternating deformation (2022), p. 5
[^R0279]: The strain path dependence of plastic deformation response of AA5754: Experiment and modeling (2013), p. 2, 3, 5
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 3, 4, 5, 11, 12, 13, 16
