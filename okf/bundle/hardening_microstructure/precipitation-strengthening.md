---
type: Model
title: precipitation strengthening
description: Precipitation strengthening is the increase in yield strength from fine second-phase particles that obstruct dislocation motion, governed by whether dislocations shear or bypass them.
tags:
- precipitation strengthening
- orowan
- dislocations
- microalloyed steel
- al-cu alloys
- carbides
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0361
  resource: /references/R0361.md
  title: Microstructure and mechanical properties stability of pre-hardening treatment in Al-Cu alloys for pre-hardening forming process
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Precipitation strengthening raises the yield strength of a matrix through fine second-phase particles that obstruct dislocation motion. The strength increment depends on particle volume fraction, size and spacing, and on whether dislocations shear the particles or bypass them by Orowan looping. In Al-Cu alloys the strength peaks when shearable theta'' precipitates dominate, while in microalloyed steels fine (Ti,Mo)C and (Nb,Mo)C carbides are the main contributors.

# Key facts

### General behaviour
- Precipitation strengthening depends on the metal system, the volume fraction and size of particles, and the particle-dislocation interaction; most precipitates raise strength but reduce ductility and toughness. [^R0373]
- Strengthening mechanism is either shearing or bypass (Orowan), and the bypass mechanism governed the pre-hardened alloy studied. [^R0361]
- The Orowan bypass contribution was smaller than the shearing contribution, so bypassing was taken as the main mechanism in the pre-hardened alloy. [^R0361]

### Al-Cu alloys
- Strength rises with precipitation up to a maximum when the structure is mainly shearable theta'' precipitates, then decreases as precipitates grow into incoherent theta and Orowan bowing becomes dominant. [^R0011]
- Theta'' precipitates are fully coherent discs on {001} planes, about 10-100 nm in diameter and 5-10 nm thick, and are weak enough to be sheared on {111} planes. [^R0011]
- Theta' and theta precipitates are too large and incoherent to be sheared, so dislocations bypass them by Orowan bowing. [^R0011]
- Total strength contributions from solid solution, grain boundary and precipitation were 228.9 MPa for PH and 251.8 MPa for NA48h-PH, consistent with measured YS. [^R0361]

### Microalloyed steels
- Strength increase comes from fine dispersed carbide or carbonitride particles, and (Ti,Mo)C precipitates hinder dislocation motion. [^R0373]
- Precipitation strengthening was not effective when the average precipitate diameter exceeded about 40 nm. [^R0373]
- Ti-Mo carbides below 15 nm gave the highest precipitation strengthening in Mo-Ti microalloyed steel. [^R0373]
- Lowering the cooling rate from direct quenching to furnace cooling coarsened (Ti,Mo)C precipitates through Ostwald ripening during reheating. [^R0373]
- Funakawa et al. used Ti and Mo microalloying in low carbon steel to reach a 780 MPa ferritic steel with about 300 MPa precipitation hardening increment. [^R0373]
- Nanometre-size (Nb,Mo)C carbides below 10 nm refined structure and strengthened Nb-Mo microalloyed low carbon steel. [^R0373]

# Equations
- Orowan bowing strength increment: $\Delta\tau_{\text{Orowan}} = \frac{2}{\lambda}\left(\frac{Gb}{4\pi\sqrt{1-\nu}}\right)\ln\left(\frac{1.225\,t_d}{b}\right)$, where $\lambda$ is tip-to-tip precipitate spacing, $G$ shear modulus, $b$ Burgers vector, $\nu$ Poisson ratio, $t_d$ precipitate thickness. [^R0011]
- Orowan bypass strengthening (pre-hardened alloy): $\Delta\sigma_{Orowan}=M\frac{0.4Gb}{\pi\sqrt{1-v}}\frac{\ln(2\bar{r}/b)}{\lambda_P}$, where $M$ Taylor factor (3.06), $G$ shear modulus (25 GPa), $b$ Burgers vector (0.286 nm), $v$ Poisson ratio (0.33), $\bar{r}$ mean precipitate radius, $\lambda_P$ interprecipitate distance. [^R0361]
- Orowan-type precipitation strength: $\sigma_p = \frac{0.538\, G b\, f^{1/2}}{d}\ln(d/2b)$, where $G$ shear modulus, $b$ Burgers vector, $f$ volume fraction and $d$ diameter of precipitates. [^R0373]
- Orowan equation: $\Delta\tau_y = \frac{Gb}{L}$, where $L$ is the spacing of particles on the slip plane. [^R0373]
- Ashby-Orowan relation with particle spacing statistics: $\Delta\tau_y = \frac{0.84\,G b}{2\pi\sqrt{1-\nu}}\cdots\ln(x/2b)/L$, with $x$ particle diameter, as reproduced in the source text. [^R0373]
- Orowan-Ashby yield increase: $\Delta\sigma_y = 0.538\,G b f^{1/2}\frac{\ln(X/2b)}{X}$, where $f$ is precipitate volume fraction and $X$ precipitate diameter (Taylor factor included). [^R0373]

# Practical guidance
- Keep (Ti,Mo)C precipitates fine, since strengthening is most effective below about 40 nm and highest below 15 nm. [^R0373]
- Avoid slow cooling such as furnace cooling after direct quenching, because it coarsens (Ti,Mo)C through Ostwald ripening. [^R0373]

# Related concepts

- [orowan looping](/hardening_microstructure/orowan-looping.md)
- [dislocation precipitate interaction](/hardening_microstructure/dislocation-precipitate-interaction.md)
- [solid solution strengthening](/hardening_microstructure/solid-solution-strengthening.md)
- [peak aging](/hardening_microstructure/peak-aging.md)
- [theta double prime precipitate](/hardening_microstructure/theta-double-prime-precipitate.md)
- [guinier-preston zone](/hardening_microstructure/guinier-preston-zone.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [cooling rate effect on Mo-Ti microalloyed medium carbon steel](/hardening_microstructure/cooling-rate-effect-on-mo-ti-microalloyed-medium-carbon-steel.md)
- [ostwald ripening](/hardening_microstructure/ostwald-ripening.md)
- [effective grain size](/hardening_microstructure/effective-grain-size.md)
- [martensite lath width](/hardening_microstructure/martensite-lath-width.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 83, 97, 98
[^R0361]: Microstructure and mechanical properties stability of pre-hardening treatment in Al-Cu alloys for pre-hardening forming process (2024), p. 5, 10, 11
[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 57, 58, 59, 60, 134, 139, 140, 144, 152
