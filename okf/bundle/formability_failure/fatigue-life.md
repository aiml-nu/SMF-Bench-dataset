---
type: Property
title: fatigue life
description: Fatigue life is the number of load cycles a component or material survives before failure, influenced by surface condition, residual stress, temperature, and environment.
tags:
- fatigue
- residual stress
- cycles to failure
- surface finish
- pwr water
- stamped valves
sources:
- id: R0308
  resource: /references/R0308.md
  title: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method
- id: R0315
  resource: /references/R0315.md
  title: Understanding the Effect of Residual Stresses on Surface Integrity and How to Measure Them by a Non-Destructive Method
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Fatigue life is the number of load cycles to failure under cyclic loading. It is reported for stamped valves under cantilever alternating reversed bending, for 508 LAS base metal and 316 SS weld under strain-controlled or stroke-controlled loading, and for machined or ground metals. It depends strongly on surface residual stress, surface roughness, hardness, machining defects, temperature and environment.

# Key facts

### Surface condition and residual stress
- Compressive residual surface stress restricts crack opening and delays crack growth, increasing fatigue strength and fatigue limit [^R0315]
- In ground EN31 steel, residual stress dominated fatigue strength over surface roughness [^R0315]
- Surface roughness and residual stress both affect fatigue strength of ground steel, and increased hardness in the surface and sublayer also raised fatigue strength [^R0315]
- Groove sharpness is a more important factor than groove depth for fatigue properties of machined Ti-6Al-4V [^R0315]
- Stamped valves: cycles to fracture increase with compressive residual stress and with removal of tensile stress [^R0308]
- Just-blanked valves failed at about 50,200 cycles with a standard deviation of 7,700 cycles [^R0308]
- Fracture surfaces of the valves showed striations but no beach marks, and cracks started at chamfer extremes where tensile stress was highest [^R0308]

### Temperature and crack growth
- At room temperature compressive residual stress decreases small microcrack propagation rate in Ti-6Al-4V, while at elevated temperatures residual stress relaxes and crack propagation is enhanced [^R0315]

### Environment and test method for 508 LAS
- Room temperature in-air fatigue life of 508 LAS base metal was about twice that in air at 300 C and under PWR water conditions [^R0364]
- Little difference in fatigue life was seen between in-air and PWR water at 300 C, possibly due to scatter or the high stroke rate equivalent to 0.1%/s strain rate [^R0364]
- Bulk fatigue lives of 508 LAS specimens were sensitive to temperature and not to environment at the tested strain rate of 0.1%/s [^R0364]
- 508 LAS base metal under strain amplitude about 0.5% in air and PWR water reached a number of cycles to failure of this order, with the disagreement on environment effect noted above [^R0364]

### Environment and test method for 316 SS weld
- Stroke-controlled test ET-F17 at 300 C in air survived significantly fewer cycles than strain-controlled ET-F07 at the same temperature, because stroke control produced strain larger than the intended 0.5% amplitude [^R0364]
- At 300 C with identical stroke amplitude (0.1944 mm) and stroke rate, PWR water specimen life was almost half that of the in-air specimen, showing a significant reduction due to PWR water [^R0364]
- Bulk fatigue lives of 316 SS weld were sensitive to temperature, test method, and PWR water at the tested strain rate of 0.01%/s [^R0364]

# Equations
None given in the source notes.

# Practical guidance
- Introduce compressive residual surface stress and remove tensile stress (for example by coining and tumbling) to increase cycles to fracture of stamped valves [^R0308]
- Control strain amplitude directly rather than stroke, since stroke control can produce strain larger than intended and shorten fatigue life [^R0364]

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [pwr water environment](/testing_characterisation/pwr-water-environment.md)
- [coining](/tooling_equipment/coining.md)
- [tumbling](/quality_defects/tumbling.md)
- [chamfer](/quality_defects/chamfer.md)
- [surface integrity](/quality_defects/surface-integrity.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [cyclic hardening](/hardening_microstructure/cyclic-hardening.md)
- [strain amplitude](/rate_temperature/strain-amplitude.md)
- [stroke control](/testing_characterisation/stroke-control.md)
- [strain control](/testing_characterisation/strain-control.md)
- [cyclic hardening and softening](/hardening_microstructure/cyclic-hardening-and-softening.md)

[^R0308]: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method (2006), p. 5, 7, 8
[^R0315]: Understanding the Effect of Residual Stresses on Surface Integrity and How to Measure Them by a Non-Destructive Method (2008), p. 14
[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 53, 73, 88
