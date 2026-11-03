---
type: Operation
title: stroke-strain mapping
description: Technique that maps applied actuator stroke to gauge area strain using calibration from an in-air test, then predicts strain when an extensometer cannot be used, as in water environment tests.
tags: []
aliases:
- stroke to strain mapping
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

Technique that maps applied actuator stroke to gauge area strain using calibration from an in-air test, then predicts strain when an extensometer cannot be used, as in water environment tests.

# Key facts

- For the EN-F18 test in PWR primary loop water, where an extensometer could not measure gauge strain, the stroke-to-strain mapping parameters estimated from the in-air ET-F17 test were used with the known applied stroke to predict strain.[^R0364]
- Predicted first-cycle hysteresis was obtained from the stroke-strain mapping function for EN-F18.[^R0364]
- The first-cycle hysteresis based on the predicted strain from the stroke-strain mapping was used to check consistency for the EN-F20 water test.[^R0364]
- Regenerated strain from the stroke-strain mapping was compared with actual strain for the ET-F17 test, to validate the method.[^R0364]

# Related concepts

- [strain-controlled fatigue test](/testing_characterisation/strain-controlled-fatigue-test.md)
- [fatigue testing](/testing_characterisation/fatigue-testing.md)
- [stroke control fatigue test](/testing_characterisation/stroke-control-fatigue-test.md)
- [extensometer](/testing_characterisation/extensometer.md)

[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 201, 281, 299
