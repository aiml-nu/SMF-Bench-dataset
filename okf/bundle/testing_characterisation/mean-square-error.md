---
type: Model
title: mean square error
description: Metric used to compare the analytical contact surface with the experimental scan point cloud.
tags: []
sources:
- id: R0076
  resource: /references/R0076.md
  title: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Metric used to compare the analytical contact surface with the experimental scan point cloud.

# Key facts

- Mean square error between analytical and experimental surfaces is computed as the average of squared nearest-neighbour distances over n samples.[^R0076]
- The FARO laser scan of the mandrel gave a mean square error of 0.0366 mm relative to the contact measurement.[^R0076]

# Equations

- $MSE = \frac{1}{n}\sum \delta_D^2$ — MSE is mean square error, n is number of samples, delta_D is distance between analytical and nearest experimental point[^R0076]

# Related concepts

- [roller contact area](/process_design_simulation/roller-contact-area.md)

[^R0076]: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation (2010), p. 7
