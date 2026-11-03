---
type: Phenomenon
title: surface roughening
description: Out-of-plane surface roughening (ridges, valleys, waviness) that develops on sheet metal during plastic deformation and can trigger localisation, necking and fracture.
tags:
- surface roughening
- orange peel
- strain localisation
- necking
- sheet metal
- surface waviness
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0517
  resource: /references/R0517.md
  title: A review on plastic deformation induced surface/interface roughening of sheet metallic materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Surface roughening is the development of out-of-plane surface profile waviness, appearing as ridges and valleys, on sheet metal during plastic deformation. It is driven by grain-scale strain heterogeneity and is generally regarded as undesirable and practically unavoidable [^R0517]. In stretching, it grows until harmonic waves deepen into valleys that lead to necking and fracture [^R0455].

# Key facts

### Occurrence and characterisation
- Roughening is caused by grain-scale strain heterogeneity during plastic deformation of sheet metals [^R0517].
- It is characterised by ridges and valleys perpendicular to the uniaxial tensile direction or rolling direction [^R0517].
- Ridge spacing ranges from a few tens to a few hundreds of microns [^R0517].
- Roughness height R is the peak-to-valley deviation from the basic wave line of the longest period within an 8.0 mm length; this separates waviness from sheet warp and thickness gradient [^R0455].

### Evolution during stretching
- Surface roughness first increases uniformly with stretching [^R0455].
- Harmonic waves then appear, and some grow into deep valleys [^R0455].
- These deep valleys lead to necking and fracture with little additional stretch [^R0455].

### Effects on forming and performance
- Roughening reduces fracture strain in stretch forming of thin foils, because free-surface roughness controls the fracture mechanism [^R0517].
- Ductile fracture criteria fail to predict this effect because they do not account for free-surface roughness [^R0517].
- Roughening can act as a source of strain localisation, causing necking and fracture at the rough location [^R0517].
- Roughening degrades reflectivity, weldability and adhesion [^R0517].

# Equations
- $R$ = roughness height, the peak-to-valley deviation from the basic wave line of the longest period within an 8.0 mm length [^R0455].

# Practical guidance
- Roughening is described as undesirable and practically unavoidable, so it should be anticipated in forming design rather than assumed absent [^R0517].

# Related concepts

- [strain at critical surface roughness](/formability_failure/strain-at-critical-surface-roughness.md)
- [necking](/formability_failure/necking.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [orange peel](/quality_defects/orange-peel.md)
- [strain induced roughness](/formability_failure/strain-induced-roughness.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [strain](/plasticity/strain.md)
- [shear band](/formability_failure/shear-band.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 318, 319
[^R0517]: A review on plastic deformation induced surface/interface roughening of sheet metallic materials (2021), p. 1, 2, 6, 7
