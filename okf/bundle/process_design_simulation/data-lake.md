---
type: Operation
title: data lake
description: Central repository storing coil properties, press events, maintenance reports, SPC data and sensor data time-stamped for correlation analysis.
tags: []
sources:
- id: R0484
  resource: /references/R0484.md
  title: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Central repository storing coil properties, press events, maintenance reports, SPC data and sensor data time-stamped for correlation analysis.

# Key facts

- The data lake collected coil tensile data, press event logs, maintenance reports, statistical process control data and in-process sensor data, with material data over nearly 2 years and maintenance, logs and SPC data over 4 years.[^R0484]
- Only maximum values per stroke were stored in the data lake to reduce dimensionality; noise maxima were not stored because they were not correlated with maintenance or quality.[^R0484]

# Related concepts

- [predictive maintenance](/process_design_simulation/predictive-maintenance.md)
- [tonnage monitoring](/testing_characterisation/tonnage-monitoring.md)

[^R0484]: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping (2023), p. 12
