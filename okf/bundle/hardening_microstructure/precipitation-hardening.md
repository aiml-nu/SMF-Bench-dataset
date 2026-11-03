---
type: Phenomenon
title: precipitation hardening
description: Precipitation hardening strengthens metals by fine second-phase particles formed through solution treatment, quenching and ageing that impede dislocation slip, as seen in 6000 series and alloy 718.
tags:
- precipitation hardening
- ageing
- 6000 series
- alloy 718
- dislocations
- quenching
sources:
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Precipitation hardening is a strengthening method in which fine second-phase particles resist dislocation slip. The alloy is heated so solute dissolves, quenched to trap it in solid solution, then aged so fine precipitates form [^R0373]. Rapid quenching is needed because slow cooling yields few large precipitates [^R0373][^R0373]. Notes on 6000 series and alloy 718 illustrate the mechanism [^R0413][^R0451].

# Key facts

### 6000 series alloys
- Strength of a formed 6000 series part rises 50-80% over the T4 temper, from combined work hardening and precipitation hardening during forming and paint cure [^R0413].
- Precipitation in T4 6000 series begins with coherent spherical GP I zones, which order into GP II (beta'') needles, then semicoherent beta' rods, and finally equilibrium beta (Mg2Si) in overaging [^R0413].
- Natural ageing at ambient temperature raises yield strength by about 84 MPa from clustering; stability is reached after about 1 month, with about 10 MPa more added up to 1 year [^R0413].

### Alloy 718
- Strengthened by ordered gamma prime Ni3(Al,Ti) and body-centred tetragonal gamma double prime Ni3Nb precipitates formed during aging [^R0451].
- Prolonged high-temperature exposure can transform them into eta and delta phases [^R0451].
- Gamma prime and gamma double prime are more likely to precipitate at 700 °C than delta phase, according to a TTT diagram [^R0451].

# Practical guidance
- Conducting hot forming near 950 °C prevents precipitation hardening [^R0451].

# Related concepts

- [solid solution strengthening](/hardening_microstructure/solid-solution-strengthening.md)
- [solution heat treatment](/hardening_microstructure/solution-heat-treatment.md)
- [paint bake](/hardening_microstructure/paint-bake.md)
- [dispersoid](/hardening_microstructure/dispersoid.md)
- [yield stress](/plasticity/yield-stress.md)
- [dynamic strain aging](/rate_temperature/dynamic-strain-aging.md)
- [stress relaxation](/springback_residual/stress-relaxation.md)

[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 15, 16
[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 12, 13, 14, 15
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 2, 3, 11
