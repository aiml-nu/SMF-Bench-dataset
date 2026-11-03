---
type: Test Method
title: thermocouple temperature measurement in extrusion dies
description: Thermocouples in extrusion die bores record die-workpiece interface temperature, and the reading depends strongly on how far the tip protrudes into the metal stream.
tags:
- extrusion
- thermocouple
- die temperature
- measurement
- die bearing
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Thermocouples placed in bores at the die bearing are used to record the die-workpiece interface temperature during extrusion. The measured value depends strongly on how far the thermocouple tip protrudes into the metal stream. Because of the steep thermal gradient from the surface into the metal, the true surface temperature is difficult to measure directly.

# Key facts

### Installation
- Thermocouples are inserted into bores from the side of the die so the weld point sits flush with or slightly above the die surface, and are fixed by a setscrew. [^R0317]

### Protrusion effects
- A thermocouple protruding above the die surface plows a groove into the extrusion, which then appears on the final extrusion surface. [^R0317]
- In the measurement series, the highest temperature was recorded when the thermocouple tip extended 0.2 mm out of the bore, plowing a 0.2 mm groove. [^R0317]

### Measured behaviour
- In a laboratory extrusion, the measured die-exit temperature rose at the start of the stroke and then stayed nearly constant through most of the press cycle, because extrusion is approximately stationary. [^R0317]

### Measurement difficulty
- Measuring the true surface temperature of an extrusion is difficult because of the steep thermal gradient from the surface into the metal stream. [^R0317]

# Practical guidance
- Install the thermocouple so the weld point sits flush with or slightly above the die surface, fixed by a setscrew. [^R0317]
- Avoid letting the tip protrude above the die surface, since it plows a groove into the extrusion surface. [^R0317]

# Related concepts

- [extrusion](/process_design_simulation/extrusion.md)
- [surface temperature of extrusion metal](/rate_temperature/surface-temperature-of-extrusion-metal.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 187, 188
