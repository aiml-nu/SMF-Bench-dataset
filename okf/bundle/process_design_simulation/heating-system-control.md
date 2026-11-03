---
type: Operation
title: heating system control
description: Control of furnace and heater frame during hot SPIF using temperature sensors and PID-type controllers to keep sheet temperature homogeneous.
tags:
- hot spif
- pid control
- temperature control
- furnace
- heating system
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Heating system control in hot SPIF regulates the furnace and heater frame using temperature sensors and PID-type controllers so that the sheet temperature stays homogeneous during forming. Two control points are used, one on the forming area and one on the flange. A sliding PI/PID law with gain switching at 500 C is applied based on the mean of two temperature measurements.

# Key facts

### Controller type and performance
- Replacing ON–OFF controllers with PID controllers reduced furnace temperature variation around the set point from about 50 C to a much smaller band, at the cost of roughly doubling the delay to reach the set value.[^R0405]
- A sliding PI/PID control law switches gains at 500 C based on the mean of two temperature measurements.[^R0405]
- At set points of 540 C and 650 C with a heating rate of 5.7 C/min, the sheet centre temperature held within about 3.5 C variation without overshoot.[^R0405]

### Control points
- Two control points are used: P1 on the sheet forming area (dynamic, moves during operation) and P2 on the flange (static), controlling furnace and heater frame respectively.[^R0405]

### Furnace limits
- The furnace saturates near 700 C at maximum power.[^R0405]
- The heating rate becomes slower between 500 C and 600 C.[^R0405]

# Equations
- Control error: $O_{error}=T_{obj}-T_{mean}$, with $T_{mean}=\frac{T_1+T_2}{2}$, where $O_{error}$ is the control error, $T_{obj}$ is the set point temperature, $T_1$ is the sheet temperature at the forming area and $T_2$ is the sheet temperature at the flange.[^R0405]

# Related concepts

- [forming temperature](/rate_temperature/forming-temperature.md)
- [hot single point incremental forming](/process_design_simulation/hot-single-point-incremental-forming.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 86, 87, 88, 89, 90
