---
type: Material
title: microstructure clone
description: Sets of 2D oligocrystal specimens cut from one block so each has a nearly identical grain structure, enabling repeated destructive tests on the same microstructure.
tags:
- microstructure clone
- oligocrystal
- EBSD
- DIC
- variability
- nickel
sources:
- id: R0006
  resource: /references/R0006.md
  title: Microstructure Clones
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A microstructure clone is a set of two-dimensional oligocrystal specimens with highly similar grain structures, cut from one initial block. The specimens are made of columnar grains that pass through the specimen thickness, so each grain can be viewed at the surface. Clones allow repeated destructive tests on effectively the same microstructure. [^R0006]

# Key facts
- Clones are sets of oligocrystal specimens with 2 to 20 grains and highly similar microstructures, made of columnar grains that pass through the specimen thickness. [^R0006]
- Columnar grains allow multiple specimens with identical grain structures to be cut from one initial block. [^R0006]
- The single layer of large grains lets each grain be viewed at the surface for EBSD or DIC. [^R0006]
- Repeated tests on clones separate deterministic deformation from statistical (stochastic) deformation and quantify variability, allowing models to be given confidence bounds. [^R0006]
- In the reported study, clones were made of 99.999% pure nickel from a disk heat treated at 1350 °C for 10 h to grow grains of about 10–20 mm. Clone specimens were 0.5 mm thick slices of tensile blanks cut by EDM. [^R0006]
- Stress-strain curves can match across clones while local strain accumulation differs. Validating a model with global stress-strain data alone is therefore not advised. [^R0006]

# Practical guidance
- Do not validate a model with global stress-strain data alone, because clones with matching stress-strain curves can show different local strain accumulation. [^R0006]
- Use repeated tests on clones to quantify variability before fitting models with confidence bounds. [^R0006]

# Related concepts

- [electron backscatter diffraction](/testing_characterisation/electron-backscatter-diffraction.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [crystal plasticity finite element model](/process_design_simulation/crystal-plasticity-finite-element-model.md)
- [stochastic variability](/hardening_microstructure/stochastic-variability.md)
- [deterministic deformation](/hardening_microstructure/deterministic-deformation.md)
- [electrical discharge machining](/tooling_equipment/electrical-discharge-machining.md)

[^R0006]: Microstructure Clones (2025), p. 2, 11, 12
