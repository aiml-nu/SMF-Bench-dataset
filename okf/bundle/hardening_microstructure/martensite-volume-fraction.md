---
type: Property
title: martensite volume fraction
description: Volume fraction of hard martensite in a dual-phase steel microstructure, which controls strength, ductility, failure mode and localization.
tags:
- dual-phase steel
- martensite
- volume fraction
- strength
- ductility
- necking
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The martensite volume fraction is the share of hard martensite in a dual-phase (DP) steel microstructure. It sets the stress level, the number of localization regions and the strength-ductility balance of the material. Its effect on the dominant failure type is reported as the key factor in DP steels.

# Key facts

### Strength
- Yield and tensile strength of DP steel increase roughly linearly with martensite volume fraction, consistent with a rule of mixtures [^R0017]
- Martensite volume fraction has a larger effect on ultimate tensile strength than on yield strength, except when martensite carbon content is low [^R0017]
- Increasing martensite volume fraction raises ultimate tensile strength [^R0017]

### Ductility and localization
- Increasing martensite volume fraction raises stresses and the number of localization regions and reduces ductility at the same mesoscopic strain [^R0017]
- Elongation decreases drastically as martensite volume fraction increases [^R0017]

### Failure
- Martensite volume fraction is the key factor determining the dominant failure type in dual-phase steels [^R0017]
- Ductile macroscopic failure by localized necking is reported as the dominant mechanism in dual-phase steels [^R0017]

# Equations
- Rule of mixtures trend (qualitative, as reported): $\sigma_{DP} \approx f_M\,\sigma_M + (1-f_M)\,\sigma_F$, where $f_M$ is the martensite volume fraction, $\sigma_M$ the martensite strength and $\sigma_F$ the ferrite strength; the notes state only a roughly linear increase of strength with $f_M$ [^R0017]

# Practical guidance
- Choose the martensite volume fraction to balance strength against ductility, since raising it increases tensile strength but reduces elongation [^R0017]

# Related concepts

- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [ductile damage](/formability_failure/ductile-damage.md)
- [strain localization](/formability_failure/strain-localization.md)
- [ductility](/formability_failure/ductility.md)
- [martensite carbon content](/hardening_microstructure/martensite-carbon-content.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 22, 23, 74, 89, 90
