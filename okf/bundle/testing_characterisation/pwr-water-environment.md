---
type: Test Method
title: pwr water environment
description: Simulated PWR primary coolant at about 300 C and 10.4-10.5 MPa, used in autoclave fatigue testing of reactor coolant system materials such as 316 SS welds.
tags:
- pwr water
- autoclave testing
- primary coolant
- fatigue
- 316 ss weld
- water chemistry
aliases:
- PWR water environment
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
Simulated pressurised water reactor (PWR) primary coolant is a high-temperature, borated, lithiated, hydrogenated water environment used in autoclave test loops. The loops operate at about 300 C and 10.4-10.5 MPa to simulate reactor coolant system conditions for fatigue testing. Under matched loading, this environment reduces the fatigue life of 316 stainless steel weld metal compared with air.

# Key facts

### Test conditions
- Test water was kept at 10.4-10.5 MPa (about 1510-1530 psi) so that the 300 C water would not steam out [^R0364]
- Water chemistry was 1000 ppm boron as H3BO3, 2 ppm Li+ as LiOH, 20% H2 with N2 balance as cover gas, dissolved oxygen below 5 ppb, and pH 7 [^R0364]
- The same water chemistry (1000 ppm B as H3BO3, 2 ppm Li+ as LiOH, 20% H2 with N2 cover gas, dissolved oxygen below 5 ppb) is reported for PWR test water [^R0364]

### Effect on fatigue
- Under the same stroke amplitude, stroke rate and 300 C, PWR water reduced the fatigue life of 316 SS weld to about half that in air [^R0364]

### Strain measurement
- Strain could not be measured with an extensometer inside the watertight autoclave, so the fatigue test was stroke controlled [^R0364]
- Gauge strain was estimated from a stroke-to-strain mapping polynomial calibrated on in-air tests [^R0364]

# Practical guidance
- Keep the autoclave pressure at 10.4-10.5 MPa to prevent steaming out of the 300 C water [^R0364]
- Because an extensometer cannot be used inside the autoclave, control the test by stroke and estimate gauge strain from a stroke-to-strain polynomial calibrated in air [^R0364]

# Related concepts

- [fatigue life](/formability_failure/fatigue-life.md)
- [stroke control](/testing_characterisation/stroke-control.md)
- [high temperature strain measurement](/testing_characterisation/high-temperature-strain-measurement.md)

[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 34, 35, 36, 47, 72, 73
