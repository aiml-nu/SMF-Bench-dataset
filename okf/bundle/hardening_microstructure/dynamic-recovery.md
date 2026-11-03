---
type: Phenomenon
title: dynamic recovery
description: Dynamic recovery is the rearrangement and annihilation of dislocations during plastic deformation, assisted by stress and strain as well as thermal activation, usually softening the metal.
tags:
- dynamic recovery
- dislocations
- work hardening
- softening
- flow stress
- cell structure
sources:
- id: R0109
  resource: /references/R0109.md
  title: Strengthening nanostructured metals through dynamic recovery
- id: R0111
  resource: /references/R0111.md
  title: Deformation Microstructure and Recovery
- id: R0279
  resource: /references/R0279.md
  title: 'The strain path dependence of plastic deformation response of AA5754: Experiment and modeling'
- id: R0372
  resource: /references/R0372.md
  title: Strain Hardening Behavior of Ultrafine-Grained Cu by Analyzing the Tensile Stress-Strain Curve
- id: R0427
  resource: /references/R0427.md
  title: Investigation of the thermo-mechanical properties of hot stamping steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dynamic recovery is recovery that takes place during deformation, in which stress and strain contribute alongside thermal activation. It rearranges and annihilates dislocations, often forming cells, subgrains and walls. In coarse-grained metals it usually softens the material, while in some nanostructured metals it can instead produce strain hardening. [^R0109][^R0111][^R0279]

# Key facts

### Mechanism and structure
- Dynamic recovery is partially thermally activated and stress or strain assisted. [^R0111]
- It reduces dislocation density and rearranges dislocations into more stable configurations such as cells and walls, mainly through cross slip. [^R0279][^R0111]
- For high stacking fault energy metals it forms 3D cell or subgrain structures during deformation. [^R0111]
- In UFG Cu it causes dislocation annihilation, giving a softening process after the first hardening stage and a low strain hardening rate. [^R0372]

### Effect on flow behaviour
- In coarse-grained metals dynamic recovery usually softens work-hardened material and reduces the hardening rate. [^R0109]
- It is described as producing softening and a steady flow stress. [^R0111]
- In nanostructured aluminum, low strain rate deformation instead produced strain hardening from dynamic recovery, which increased uniform elongation. [^R0109]
- In the literature, uniform elongation is expected to be negligible for aluminum grain sizes below about 1 μm, which the nanostructured aluminum result contrasts with. [^R0109]
- In AA5754 dynamic recovery becomes more active at pre-strains above about 10 %, compensating the aging effect and reducing yield strength on reloading. [^R0279]
- In 22MnB5, dynamic annihilation and recovery occur above about 650 °C at low strain rates, flattening the flow curve. [^R0427]

### Controlling factors
- Dynamic recovery is enhanced by high stacking fault energy, low solute and particle concentration, high deformation temperature, high strain and high strain rate. [^R0111]
- A low strain rate gives longer time for thermal activation, promoting dynamic recovery as a high deformation temperature does. [^R0111]
- Decreasing deformation temperature or increasing strain rate suppresses dynamic recovery and increases dislocation storage, improving strain hardening and uniform elongation. [^R0372]

# Equations
No equations are given in the source notes.

# Practical guidance
- To suppress dynamic recovery and keep strain hardening, decrease deformation temperature or increase strain rate. [^R0372]
- To promote dynamic recovery, use high deformation temperature or low strain rate. [^R0111]

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [static recovery](/hardening_microstructure/static-recovery.md)
- [grain boundary sliding](/hardening_microstructure/grain-boundary-sliding.md)
- [uniform elongation](/formability_failure/uniform-elongation.md)
- [recovery](/hardening_microstructure/recovery.md)
- [stacking fault energy](/hardening_microstructure/stacking-fault-energy.md)
- [zener hollomon parameter](/rate_temperature/zener-hollomon-parameter.md)
- [cross slip](/hardening_microstructure/cross-slip.md)
- [dislocation cell](/hardening_microstructure/dislocation-cell.md)
- [dynamic strain aging](/rate_temperature/dynamic-strain-aging.md)

[^R0109]: Strengthening nanostructured metals through dynamic recovery (2025), p. 1, 2, 6, 7, 8
[^R0111]: Deformation Microstructure and Recovery (2020), p. 6, 10, 11, 12
[^R0279]: The strain path dependence of plastic deformation response of AA5754: Experiment and modeling (2013), p. 1, 3
[^R0372]: Strain Hardening Behavior of Ultrafine-Grained Cu by Analyzing the Tensile Stress-Strain Curve (2008), p. 3, 4
[^R0427]: Investigation of the thermo-mechanical properties of hot stamping steels (2006), p. 3
