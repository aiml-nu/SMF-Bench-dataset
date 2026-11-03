---
type: Operation
title: stroke control
description: Driving a fatigue frame by crosshead displacement when extensometry is not possible, with strain estimated from a stroke-strain map.
tags: []
sources:
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Driving a fatigue frame by crosshead displacement when extensometry is not possible, with strain estimated from a stroke-strain map.

# Key facts

- For the PWR test the stroke amplitude was 0.1813 mm at 0.0363 mm/s with a 20 s cycle period, chosen from FE models of the 300 C tensile test to give about 0.5% gauge strain amplitude.[^R0364]
- The stroke-to-strain mapping polynomial was calibrated from in-air stroke control tests under matching temperature, stroke amplitude, and stroke rate.[^R0364]
- A stroke amplitude of 0.1944 mm (stroke rate 0.003888 mm/s, cycle period 200 s) was used for 316 SS weld stroke-controlled fatigue tests in air and PWR water at 300 oC, chosen from a stroke versus strain calibration from a tensile test.[^R0364]
- In stroke control, the strain generated varies with cyclic hardening or softening, producing increased or decreased strain amplitude relative to a strain-controlled test.[^R0364]

# Related concepts

- [fatigue life](/formability_failure/fatigue-life.md)
- [pwr water environment](/testing_characterisation/pwr-water-environment.md)
- [high temperature strain measurement](/testing_characterisation/high-temperature-strain-measurement.md)
- [strain control](/testing_characterisation/strain-control.md)
- [cyclic hardening and softening](/hardening_microstructure/cyclic-hardening-and-softening.md)

[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 36, 47, 48, 72, 73, 82
