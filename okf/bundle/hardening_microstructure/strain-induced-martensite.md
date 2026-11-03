---
type: Phenomenon
title: strain-induced martensite
description: Martensite formed from austenite during plastic deformation, mainly in metastable austenitic stainless steels, where alpha' or epsilon phases nucleate at defects and drive TRIP hardening.
tags:
- martensite
- austenitic stainless steel
- TRIP
- phase transformation
- plastic deformation
- stacking fault energy
sources:
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strain-induced martensite is martensite formed from austenite during plastic deformation. In austenitic stainless steels it appears as alpha' (bcc or bct) or epsilon (hcp) martensite. It nucleates at shear band intersections and at epsilon martensite, twin or dislocation features, and it drives TRIP hardening when the austenite is stable enough to transform [^R0373].

# Key facts

### Nucleation
- Favoured nucleation sites for alpha' martensite are intersections of shear bands, epsilon martensite plates, twin plates and dislocation pile-ups [^R0373].
- Epsilon martensite often forms first as a transition phase and assists alpha' formation [^R0373].

### Phase type
- In austenitic stainless steels, strain-induced martensite is either alpha' (bcc or bct) or epsilon (hcp) [^R0373].

### Kinetics and loading
- The martensite fraction follows an Olson-Cohen kinetics relation with a fitting exponent n usually at least 2 [^R0373].
- The transformation is more pronounced in biaxial tension than in uniaxial tension [^R0373].

### Stacking fault energy and hardening
- Low stacking fault energy (below about 20 mJ/m2) favours strain-induced martensite and raises the work hardening rate of austenite [^R0373].

### Example
- In a CG Cu-bearing steel, strain-induced alpha' martensite rose from about 2.3% before testing to about 65.5% near the fracture end [^R0373].

# Equations
- Olson-Cohen type kinetics for the volume fraction of alpha' martensite: $f'=1-\exp\left[-\beta\left(1-\exp(-\alpha\varepsilon)\right)^{n}\right]$ [^R0373], where $f'$ is the volume fraction of alpha' martensite at strain $\varepsilon$, $\alpha$ and $\beta$ are temperature-dependent parameters, $\varepsilon$ is the plastic strain, and $n$ is a dimensionless fitting exponent (usually at least 2) [^R0373].

# Practical guidance
- Use low stacking fault energy austenite (below about 20 mJ/m2) when strain-induced martensite and higher work hardening are wanted [^R0373].

# Related concepts

- [transformation-induced plasticity](/hardening_microstructure/transformation-induced-plasticity.md)
- [stacking fault energy](/hardening_microstructure/stacking-fault-energy.md)
- [Kurdjumov-Sachs orientation relationship](/hardening_microstructure/kurdjumov-sachs-orientation-relationship.md)
- [austenite stability](/hardening_microstructure/retained-austenite-stability.md)
- [md30 temperature](/hardening_microstructure/md30-temperature.md)

[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 24, 30, 75, 83
