---
type: Process
title: equal channel angular pressing
description: Equal channel angular pressing (ECAP) is a severe plastic deformation process that pushes a bar through a die with an internal channel bend to impose large shear strain and produce ultrafine grains without changing cross-section.
tags:
- sheet metal
- severe plastic deformation
- ecap
- ultrafine grain
- shear strain
- copper
sources:
- id: R0001
  resource: /references/R0001.md
  title: Plasticity of Metals and Intermetallics (Plasticity Lecture, Introduction)
- id: R0340
  resource: /references/R0340.md
  title: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique
- id: R0372
  resource: /references/R0372.md
  title: Strain Hardening Behavior of Ultrafine-Grained Cu by Analyzing the Tensile Stress-Strain Curve
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Equal channel angular pressing (ECAP) is a severe plastic deformation (SPD) method in which material is pressed through a channel with an angle, or through a die with an internal channel bend, to impose large shear strain. It produces ultrafine grains without changing the cross-section of the bar. Strain localization is a known issue in the process [^R0001][^R0340].

# Key facts

### Process and strain
- The ECAP die used has an internal channel angle of 90 degrees and an outer angle of 0 degrees, imposing an effective strain of about one per pass [^R0340].
- ECAP with route Bc rotates the bar 90 degrees in the same direction between passes [^R0340].
- ECAP is one of two SPD methods approaching industrial scale [^R0001].
- Strain localization during ECAP can be analysed by finite element simulation [^R0001].

### Microstructure and application
- UFG Cu rods were produced by ECAP with route Bc at room temperature for 8 and 16 passes [^R0372].
- Increasing passes from 8 to 16 made grains more equiaxed (aspect ratio decreased from 1.57 to 1.17) and raised the high-angle grain boundary fraction from about 43% to about 74% [^R0372].

### Mechanical behaviour
- ECAP saturates dislocation accumulation, consuming strain hardening capability and making further hardening difficult in later tension [^R0340].

# Practical guidance
- Route Bc, with the bar rotated 90 degrees in the same direction between passes, was used to produce the UFG Cu rods [^R0340][^R0372].
- Higher pass numbers (8 to 16) were associated with more equiaxed grains and a higher high-angle boundary fraction [^R0372].

# Related concepts

- [ultrafine-grained metal](/hardening_microstructure/ultrafine-grained-metal.md)
- [severe plastic deformation](/hardening_microstructure/severe-plastic-deformation.md)
- [strain localization](/formability_failure/strain-localization.md)
- [high pressure torsion](/hardening_microstructure/high-pressure-torsion.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [high-angle grain boundary](/hardening_microstructure/high-angle-grain-boundary.md)
- [dynamic recovery](/hardening_microstructure/dynamic-recovery.md)

[^R0001]: Plasticity of Metals and Intermetallics (Plasticity Lecture, Introduction) (2024), p. 16
[^R0340]: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique (2021), p. 2, 5
[^R0372]: Strain Hardening Behavior of Ultrafine-Grained Cu by Analyzing the Tensile Stress-Strain Curve (2008), p. 2, 5
