---
type: Model
title: vegter yield criterion
description: 'Vegter yield criterion: a plane stress yield locus built by Bezier interpolation of measured yield points and tangents, flexible but parameter-heavy and experimentally demanding.'
tags:
- yield criterion
- plane stress
- bezier interpolation
- anisotropy
- vegter
- sheet metal
aliases:
- Vegter yield criterion
sources:
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Vegter yield criterion is a planar yield locus criterion developed for sheet metal that describes the plane stress state. It is constructed by Bezier interpolation between experimentally measured yield points, using tangents derived from Drucker's postulate. Compared with Hill48, it is more flexible for initial yielding but requires many mechanical tests and parameters.

# Key facts

### Applicability and flexibility
- Developed for sheet metal and describes the plane stress state [^R0302]
- More flexible than Hill48 for initial yielding [^R0302]
- Built by Bezier interpolation of experimentally measured yield points in the first quadrant [^R0302][^R0407]

### Experimental input
- Requires about 10 mechanical tests [^R0302]
- Uses equi-biaxial, plane strain tension, uniaxial tension and shear points, with tangents from Drucker's postulate [^R0302]
- Needs experiments at 0, 45 and 90 degrees to determine 17 parameters [^R0302]
- Each reference point needs three parameters (two principal stresses and a strain-rate ratio) [^R0407]
- Up to 17 parameters are needed to describe planar anisotropy [^R0407]

### Disadvantages
- Unfriendly form that is unsuited to analytical computation [^R0407]
- Large number of required experiments (uniaxial, biaxial, plane strain, pure shear) [^R0407]
- Requires advanced mathematical skill [^R0407]

# Equations
No equations were given in the source notes for this criterion.

# Practical guidance
- Where a more flexible initial-yield description is needed than Hill48, the Vegter criterion can be considered, provided the experimental program at 0, 45 and 90 degrees plus equi-biaxial, plane strain and shear tests is available [^R0302][^R0407]

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [hill 48 yield criterion](/plasticity/hill-48-yield-criterion.md)
- [yield locus](/plasticity/yield-locus.md)

[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 81, 83, 84
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 43, 44
