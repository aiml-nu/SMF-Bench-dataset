---
type: Defect
title: delamination
description: Separation between layers of a laminated, sandwich or printed composite structure, driven by residual stress, bond quality, or microcracking under loading or forming.
tags:
- delamination
- sandwich sheet
- composite
- springback
- interlayer bond
- additive manufacturing
sources:
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Delamination is the separation of layers within a laminated or sandwich structure, such as plies of carbon fibre reinforced polymer, cover sheets from an adhesive or core, or printed layers in polymer additively manufactured tools. It is initiated by microcracks in the resin-rich interlaminar region or by residual stress from differing spring-back of the layers, and it reduces strength. In sheet forming it is controlled by the interlayer bond and the forming conditions.

# Key facts

### Causes
- Residual stresses from different spring-back of cover layers can cause delamination, sometimes appearing after hours or days. [^R0406]
- Delamination is one of the dominant factors causing premature failure of carbon fibre reinforced polymer composites; microcracks start in the resin-rich interlaminar region or at the laminate edge and grow into a delamination zone. [^R0113]
- Stiffer particles can induce early damage at the lamina-matrix interface, so blindly increasing particle stiffness may not improve integrity if the interface is critical. [^R0113]

### Influencing factors and mitigation
- Higher infill density increases the bonding area between layers, which reduces the likelihood of delamination and fracture. [^R0550]
- Printing with layers perpendicular to compressive forming forces minimises the risk of delamination. [^R0550]

### Forming studies
- Delamination of sandwich sheets during forming was described with a preliminary design model and checked numerically. [^R0406]

# Equations
- Approximate delamination angle for different layers, where $\alpha_d$ is the delamination angle, $\alpha$ the bending angle, $R_{p0.2}$ the yield strength, $E$ the Young's modulus, $s_i$ and $s_a$ the inner and outer layer thicknesses, $s_{ad}$ the adhesive thickness, and $R_{bend}$ the bending radius: $\alpha_d \approx 3\,\alpha\,\frac{R_{p0.2}}{E}\cdot\frac{s_i R_{bend}+s_i s_i+s_{ad}s_i-s_a R_{bend}}{s_i s_a}$ [^R0406]

# Practical guidance
- Delamination is reduced by choosing a softer inner layer, a thinner inner layer, overbending, or pre-bending with a smaller radius. [^R0406]
- Increase infill density to raise the interlayer bonding area. [^R0550]
- Orient printed layers perpendicular to compressive forming forces. [^R0550]

# Related concepts

- [particle toughened interlaminar region](/formability_failure/particle-toughened-interlaminar-region.md)
- [fracture toughness](/formability_failure/fracture-toughness.md)
- [sandwich sheet](/formability_failure/sandwich-sheet.md)
- [springback](/springback_residual/springback.md)
- [sandwich sheet forming](/plasticity/sandwich-sheet-forming.md)
- [fused filament fabrication tooling](/tooling_equipment/fused-filament-fabrication-tooling.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 91, 103
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 98, 107, 108, 118
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 97
