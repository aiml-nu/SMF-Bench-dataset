---
type: Material
title: retained austenite
description: Metastable austenite retained at room temperature in steels that can transform to martensite under strain, controlling TRIP behaviour, strength and ductility.
tags:
- retained austenite
- trip steel
- metastable austenite
- strain-induced transformation
- carbon partitioning
- work hardening
sources:
- id: R0137
  resource: /references/R0137.md
  title: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength
- id: R0289
  resource: /references/R0289.md
  title: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel
- id: R0357
  resource: /references/R0357.md
  title: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Retained austenite is metastable face-centred cubic austenite that remains in a steel at room temperature after processing. Under deformation it can transform to fresh martensite, which raises strength and ductility in TRIP-type steels. Its stability is controlled largely by carbon and manganese partitioning and by the austenite's carbon content and grain size.[^R0357][^R0373][^R0137]

# Key facts

### Classification and stability
- Bulk (island) and film retained austenite can differ in carbon content and therefore in transformation stability, so separate effective transformation energies are used for each.[^R0357]
- Film retained austenite is thinner than about 100 nm and lies between fine martensite laths, so it cannot be resolved by EBSD.[^R0357]
- Block-like retained austenite transforms to martensite easily and gives high deformability, while film-like retained austenite is highly stable and helps arrest crack propagation.[^R0373]
- Nickel, manganese and similar austenite stabilising elements promote metastable retained austenite at room temperature.[^R0373]
- Nickel reduced the free energy of bainitic transformation and extended the bainite nucleation regime; the Ni-bearing steel had carbon content of about 19.1% in film-like RA versus lower in the Ni-free steel.[^R0373]
- The resistance of austenite to strain-induced transformation in intercritically annealed medium Mn steels depends strongly on intercritical annealing temperature, which sets the equilibrium austenite fraction and its C and Mn enrichment.[^R0137]
- Single intercritical annealing that yields martensite only through incomplete austenite stabilisation leaves austenite with reduced C and Mn partitioning.[^R0137]

### Quantities and measurement
- Retained austenite volume fraction can be obtained by subtracting the new martensite volume fraction from the initial austenite volume fraction.[^R0357]
- In as-received QP980 steel, EBSD gave about 9.8 vol% bulk retained austenite, while X-ray diffraction gave about 16.2 vol% total, implying about 6.4 vol% film austenite not visible to EBSD.[^R0357]
- In a medium manganese (10 wt%) TRIP steel the initial retained austenite volume fraction was 66%.[^R0289]
- Stamping into T-shape panels reduced retained austenite by 11 to 59% relative to the initial value, depending on deformation mode and strain path.[^R0289]

### Effect on mechanical behaviour
- A lower effective critical transformation energy for bulk austenite accelerates transformation and produces more fresh martensite, increasing hardening in the later stage of the stress-strain curve.[^R0357]
- Work hardening behaviour is directly related to the transformation rate of retained austenite, which depends on its carbon content and grain size.[^R0373]
- Higher austenite strength and high stability of austenite favour thinner bainitic ferrite laths.[^R0373]

# Practical guidance
- Intercritical annealing temperature should be chosen to control austenite fraction and its C and Mn enrichment; single intercritical annealing with incomplete austenite stabilisation leaves austenite with reduced C and Mn partitioning.[^R0137]

# Related concepts

- [transformation-induced plasticity](/hardening_microstructure/transformation-induced-plasticity.md)
- [austenite stability](/hardening_microstructure/retained-austenite-stability.md)
- [strain-induced transformation](/hardening_microstructure/strain-induced-transformation.md)
- [intercritical annealing](/hardening_microstructure/intercritical-annealing.md)
- [double soaking heat treatment](/hardening_microstructure/double-soaking-heat-treatment.md)
- [strain induced martensite transformation](/hardening_microstructure/strain-induced-martensite-transformation.md)
- [deformation mode](/plasticity/deformation-mode.md)
- [martensite](/hardening_microstructure/martensite.md)
- [deformation-induced martensite transformation](/hardening_microstructure/deformation-induced-martensite-transformation.md)
- [fresh martensite](/hardening_microstructure/fresh-martensite.md)
- [quenching and partitioning steel](/hardening_microstructure/quenching-and-partitioning-steel.md)
- [hydrostatic stress](/plasticity/hydrostatic-stress.md)

[^R0137]: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength (2019), p. 2
[^R0289]: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel (2018), p. 12
[^R0357]: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels (2023), p. 5, 10, 11, 18, 19, 40
[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 52, 53, 56, 57, 80, 93, 95
