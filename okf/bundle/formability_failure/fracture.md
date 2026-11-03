---
type: Defect
title: fracture
description: Fracture is the separation of sheet, film or tube material, by brittle atomic-plane separation or tearing from crack growth, which limits formability.
tags:
- fracture
- formability
- crack growth
- necking
- sheet metal
- tube hydroforming
sources:
- id: R0002
  resource: /references/R0002.md
  title: Microstructural Inelastic Fingerprints and Data-Rich Predictions of Plasticity and Damage in Solids
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0450
  resource: /references/R0450.md
  title: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions
- id: R0471
  resource: /references/R0471.md
  title: 'Friction and lubrication modelling in sheet metal forming: Influence of lubrication amount, tool roughness and sheet coating on product quality'
- id: R0488
  resource: /references/R0488.md
  title: 'Hydroforming highlights: sheet hydroforming and tube hydroforming'
- id: R0504
  resource: /references/R0504.md
  title: 'ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Fracture is the separation of material, either by brittle separation of atomic planes driven by normal stresses or by tearing of sheet or tube during forming. In the knowledge base it is modelled as crack growth, for example under mode-I loading of a notched thin film. Fracture is taken as the final separation of the specimen or sheet, the endpoint for recording fracture-related properties.[^R0038][^R0002][^R0504]

# Key facts

### Mechanisms
- Brittle fracture is driven by normal stresses that act to separate one atomic plane.[^R0038]
- In fracture, broken atomic bonds are not allowed to reform, unlike in yielding.[^R0038]
- A notched thin-film specimen under lateral loading is a benchmark for mode-I crack growth in the model binary alloy.[^R0002]

### Occurrence in forming
- Tearing of the sheet in regions of high strain is treated as fracture; the final separation occurs at the limit strain state and is detected as the first visible crack in strain recordings.[^R0471][^R0038]
- Tube forms of fracture include bottom fracture in cups and necking and bursting in tubes, which limit formability.[^R0488]
- In tube hydroforming, when the wall thinning ratio exceeds the strain hardening exponent, necking and bursting occur.[^R0488]
- Bursting in free hydraulic bulging of tubes with thickness deviation is near the thinnest point at the axial centre.[^R0488]
- In incremental forming, tearing is typically caused by excessive thinning at steep wall angles.[^R0405]
- Fracture occurs at greater wall angles due to thinning and can occur below 90 degrees in single-stage forming.[^R0405]

### Front fender case
- Maximum failure values above 1.0 at four corners of the front fender indicated cracking; a visible crack formed at one lower corner.[^R0471]
- High friction in the blankholder area caused the failure criteria to exceed 1.0.[^R0471]

### Hot biaxial and test observations
- In all hot biaxial tests fracture occurred very close to the specimen centre within the gauge area, indicating the modified design works across test conditions.[^R0450]
- Plane-strain and uniaxial cracks were oriented approximately vertically.[^R0450]

### Test definition
- Fracture is deemed to occur when total separation of the test piece occurs; computer controlled tests use fracture criteria given in Figure A.2 of the standard.[^R0504]

# Practical guidance
- Control thinning at steep wall angles in incremental forming to avoid tearing.[^R0405]
- Keep wall thinning ratio below the strain hardening exponent in tube hydroforming to avoid necking and bursting.[^R0488]
- Reduce friction in the blankholder area, where high friction raised failure criteria above 1.0 in the front fender.[^R0471]

# Related concepts

- [necking](/formability_failure/necking.md)
- [damage](/formability_failure/damage.md)
- [phase field damage model](/formability_failure/phase-field-damage-model.md)
- [yielding](/plasticity/yielding.md)
- [maximum principal stress criterion](/plasticity/maximum-principal-stress-criterion.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [wall angle](/formability_failure/wall-angle.md)
- [fracture forming limit curve](/formability_failure/fracture-forming-limit-curve.md)
- [cruciform specimen](/testing_characterisation/cruciform-specimen.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [tube hydroforming](/tooling_equipment/tube-hydroforming.md)

[^R0002]: Microstructural Inelastic Fingerprints and Data-Rich Predictions of Plasticity and Damage in Solids (2020), p. 5, 6
[^R0038]: Slides on Yield Criteria (2018), p. 2
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 22, 26
[^R0450]: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions (2022), p. 14, 17, 18, 24
[^R0471]: Friction and lubrication modelling in sheet metal forming: Influence of lubrication amount, tool roughness and sheet coating on product quality (2017), p. 7
[^R0488]: Hydroforming highlights: sheet hydroforming and tube hydroforming (2004), p. 6
[^R0504]: ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature (2019), p. 6
