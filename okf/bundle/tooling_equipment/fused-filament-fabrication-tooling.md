---
type: Equipment
title: fused filament fabrication tooling
description: Fused filament fabrication (FFF) as an additive route for printing polymer sheet metal forming tools, with the print parameters chosen for them.
tags:
- fused filament fabrication
- additive manufacturing
- polymer tooling
- sheet metal forming
- print parameters
- layer thickness
sources:
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Fused filament fabrication (FFF) is an additive manufacturing process used to print polymer sheet metal forming tools such as punches and dies. Its print parameters, including orientation, layer thickness, shell thickness and infill density, are chosen to suit the vertical forming loads and the required strength and accuracy. FFF was selected over vat photopolymerisation for this application.

# Key facts

### Orientation and layers
- Tool printing orientation was chosen so that layers are perpendicular to the vertical forming forces, which reduces the risk of delamination between layers.[^R0550]
- A layer thickness of 0.1 mm was selected because thinner layers improve interlayer adhesion and density and reduce void formation, which weakens layer adhesion and tool strength.[^R0550]

### Shell and infill
- Shell thickness was fixed at 2.10 mm, double the default 1.05 mm, because double wall thickness gave higher geometrical accuracy.[^R0550]
- An infill density of 50% was chosen as a balance between printing time, material volume and component strength.[^R0550]

### Process selection
- FFF printed parts were less accurate than vat photopolymerisation printed parts but had lower surface roughness perpendicular to the print direction (Ra 2.96 µm versus 1.43 µm) and needed no post-processing, so FFF was selected.[^R0550]

# Practical guidance
- Print tools with layers perpendicular to the vertical forming forces to reduce delamination risk.[^R0550]
- Use a 0.1 mm layer thickness to improve interlayer adhesion and density and limit voids.[^R0550]
- Use double the default shell thickness (2.10 mm rather than 1.05 mm) to improve geometrical accuracy.[^R0550]
- Use 50% infill as a compromise between printing time, material volume and strength.[^R0550]

# Related concepts

- [delamination](/quality_defects/delamination.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [springback](/springback_residual/springback.md)

[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 97, 98
