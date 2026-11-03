---
type: Property
title: austenite stability
description: Resistance of retained austenite to transforming into martensite under deformation or cooling, controlled mainly by carbon enrichment, morphology and grain size.
tags:
- retained austenite
- austenite stability
- TRIP
- carbon partitioning
- grain size
- stacking fault energy
aliases:
- retained austenite stability
sources:
- id: R0137
  resource: /references/R0137.md
  title: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Retained austenite stability is the resistance of retained austenite to transforming into martensite on deformation or on cooling. It governs whether the TRIP effect occurs and how much strain hardening it provides. Stability is set mainly by carbon and manganese enrichment from partitioning during intercritical annealing, and also by morphology, interface area and grain size.[^R0373][^R0137]

# Key facts

### Composition and partitioning
- Carbon partitioning from martensite into untransformed austenite raises the carbon content and stability of retained austenite in quenched and partitioned steels.[^R0373]
- Carbon content is the most critical factor governing stability; higher carbon lowers the martensite start temperature and increases stability.[^R0373]
- Carbon content of film-like retained austenite in Ni-bearing steel was about 19% higher than in Ni-free steel (1.289 wt% versus 1.082 wt%).[^R0373]
- Austenite stability in medium Mn steels is controlled mainly by the intercritical annealing temperature, which sets the austenite fraction and its C and Mn content.[^R0137]
- Stacking fault energy is a main common factor controlling strain-induced martensite nucleation; it depends on alloy composition and temperature.[^R0373]

### Morphology and microstructure
- Film-like retained austenite with high interface area attracts carbon segregation and reaches higher stability than block-like austenite.[^R0373]
- Fe-C clusters in bainitic ferrite consume carbon from nearby austenite and reduce the stability of film-like retained austenite.[^R0373]
- Ni makes film-like retained austenite highly stable in a side-by-side nanostructure, giving higher strain hardening and a stronger TRIP effect at high strain.[^R0373]
- The interlocked Ni-free nanostructure gives higher strain hardening at low strain but a weaker TRIP effect at high strain.[^R0373]

### Grain size
- Grain size below about 1 um increases elastic strain energy for martensite nucleation and austenite stability, sharply reducing strain-induced martensite and causing a shift to twinning.[^R0373]
- Elastic strain energy for martensite nucleation was about 850 MJ/m3 in the 350 nm NG/UFG steel but only about 5 MJ/m3 in the 22 um CG steel.[^R0373]

# Equations
- $\%C_{\gamma}$: carbon content of retained austenite (wt%); higher $\%C_{\gamma}$ lowers $M_s$ and increases stability.[^R0373]
- $E_{el}$: elastic strain energy for martensite nucleation (MJ/m$^3$); reported as about 850 MJ/m$^3$ at 350 nm grain size and about 5 MJ/m$^3$ at 22 um.[^R0373]

# Practical guidance
- Control intercritical annealing temperature to set austenite fraction and its C and Mn content in medium Mn steels.[^R0137]
- Use film-like, high-interface-area austenite morphology where a high-stability, strong-TRIP response is desired.[^R0373]

# Related concepts

- [transformation-induced plasticity](/hardening_microstructure/transformation-induced-plasticity.md)
- [retained austenite](/hardening_microstructure/retained-austenite.md)
- [intercritical annealing](/hardening_microstructure/intercritical-annealing.md)
- [strain-induced transformation](/hardening_microstructure/strain-induced-transformation.md)
- [nickel addition in bainite-austenite steel](/hardening_microstructure/nickel-addition-in-bainite-austenite-steel.md)
- [stacking fault energy](/hardening_microstructure/stacking-fault-energy.md)
- [trip effect](/hardening_microstructure/trip-effect.md)
- [nano bainite](/hardening_microstructure/nano-bainite.md)
- [strain energy of martensite transformation](/hardening_microstructure/strain-energy-of-martensite-transformation.md)
- [grain refinement](/hardening_microstructure/grain-refinement.md)
- [strain-induced martensite](/hardening_microstructure/strain-induced-martensite.md)

[^R0137]: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength (2019), p. 2
[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 21, 22, 24, 77, 91, 115, 116, 118, 151
