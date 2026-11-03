---
type: Property
title: ductility
description: Ductility is a material's capacity to deform plastically before fracture, commonly measured by elongation or strain at fracture in the tensile test.
tags:
- ductility
- fracture
- elongation
- strain hardening
- bendability
- forming limits
sources:
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0321
  resource: /references/R0321.md
  title: Introduction to Sheet Metal Forming Processes
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0334
  resource: /references/R0334.md
  title: Necking and Fracture during Tensile Testing
- id: R0378
  resource: /references/R0378.md
  title: Strain Hardening & Strength (Technical Tidbits Issue No. 17)
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0480
  resource: /references/R0480.md
  title: 'Fine-Edge Blanking (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Ductility is the ability of a material to deform plastically before it fractures. It is treated as a basis for forming limits in bulk metal forming and as a primary factor in bendability. It is commonly gauged by elongation or reduction of area measured in a tensile test. Strain to fracture depends on void nucleation and growth and can be orientation, temperature and strain-rate dependent.[^R0321][^R0044][^R0050][^R0213]

# Key facts

### Definition and measurement
- Ductility is the ability to deform plastically before failure and is linked to strain hardening.[^R0321]
- Ductility is commonly gauged by the elongation percentage from a tensile test.[^R0213][^R0321]
- Measures of strain at fracture are elongation or reduction of area; materials are classed by reduction of area: above 50% ductile, below 10% semibrittle, and notch brittle when a notch sharply reduces a moderate reduction of area.[^R0327]
- Nominal elongation at fracture has little real significance because it does not correspond to the true strain in the neck at fracture.[^R0334]
- For HY-100 steel, elongation to failure varied widely with gauge length and was larger for specimens with lower aspect ratio, because nearly all post-peak elongation occurs in the neck.[^R0334]
- Percent elongation is a better quality indicator than tensile strength because inclusions and porosity strongly reduce it.[^R0327]

### Influencing factors
- Ductility is orientation dependent in the same way as fracture toughness.[^R0050]
- In some materials showing dynamic strain aging, a minimum in ductility and toughness occurs.[^R0050]
- Ductility decreases as strength from strain hardening increases; elongation decreases rapidly with increasing cold work.[^R0334][^R0378]
- Heat-treated or hardened metals are usually less bendable and may need hot bending or annealing.[^R0213]

### Forming and limits
- Ductility limits plastic strain a sheet or solid can reach before failure, governed by localization, necking and void growth.[^R0456][^R0044]
- In plane strain tension, ductility is often limited by highly intense band localizations preceded by only a small amount of diffuse necking growth.[^R0456]
- Higher ductility gives higher deformation capacity so that material in the deformation area flows without fracture as the punch moves.[^R0480]
- In fine-blanking, low yield and tensile strength improve lubrication conditions, sheared-edge quality and tool life.[^R0480]

# Equations
- Percent elongation at fracture: $e_f = \frac{l_f - l_0}{l_0}\times 100$, where $e_f$ is percent elongation, $l_0$ is original gauge length and $l_f$ is final gauge length.[^R0327]

# Practical guidance
- Balance strength and ductility: select the highest strength material that still meets the design formability requirement for a part such as a connector.[^R0378]

# Related concepts

- [necking](/formability_failure/necking.md)
- [formability](/formability_failure/formability.md)
- [void nucleation](/formability_failure/void-nucleation.md)
- [minimum bend radius](/formability_failure/minimum-bend-radius.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [fracture toughness](/formability_failure/fracture-toughness.md)
- [dynamic strain aging](/rate_temperature/dynamic-strain-aging.md)
- [outside bend cracking](/quality_defects/outside-bend-cracking.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [uniform elongation](/formability_failure/uniform-elongation.md)
- [final fracture](/formability_failure/final-fracture.md)

[^R0044]: Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter) (2000), p. 9
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 72, 73
[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 19, 21
[^R0321]: Introduction to Sheet Metal Forming Processes (2001), p. 21
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 42
[^R0334]: Necking and Fracture during Tensile Testing (2020), p. 4, 5
[^R0378]: Strain Hardening & Strength (Technical Tidbits Issue No. 17) (2010), p. 2
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 264
[^R0480]: Fine-Edge Blanking (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 6
