---
type: Test Method
title: laser scanning
description: Laser scanning is a 3D point-cloud measurement technique used to capture formed workpiece and mandrel surfaces for validating contact models and measuring curvature.
tags:
- laser scanning
- point cloud
- metrology
- flow forming
- curvature measurement
- validation
sources:
- id: R0076
  resource: /references/R0076.md
  title: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation
- id: R0273
  resource: /references/R0273.md
  title: 'Form-Free Metal Shaping Using Additive Sheet Forming (ASF): Experimental Curvature Analysis and Surrogate Models for Thin Steel Sheets'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Laser scanning is used to capture three-dimensional surface geometry of formed workpieces and mandrels as point clouds. The measured surfaces are compared with analytical predictions to validate the contact model. Scanned specimens can also be processed into mid-line curves to quantify curvature.

# Key facts

### Instrumentation and accuracy
- A FARO laser scan arm with accuracy comparable to conventional contact measurement (±0.01 mm) captured the 3D surface of the flow formed workpiece and mandrel [^R0076]
- Specimens were 3D laser scanned at about 0.5 mm point spacing [^R0273]

### Registration and validation
- Analytical and experimental point clouds were registered by axial and angular perturbation to minimize mean nearest-neighbour distance and mean square error [^R0076]

### Mid-line reconstruction
- The unwelded bottom side was resampled on a 2 x 2 mm grid and averaged across width to give mid-line points [^R0273]
- Mid-line was rebuilt as a degree-4 NURBS with 25 control points, deviating on average 0.01 mm from the interpolated curve [^R0273]
- Edge spikes were treated as scan or differentiation artefacts and excluded [^R0273]

# Practical guidance
- Register analytical and experimental point clouds by axial and angular perturbation, minimizing mean nearest-neighbour distance and mean square error [^R0076]
- Exclude edge spikes from mid-line data as scan or differentiation artefacts [^R0273]

# Related concepts

- [mean square error](/testing_characterisation/mean-square-error.md)
- [plasticine physical modelling](/testing_characterisation/plasticine-physical-modelling.md)
- [curvature](/springback_residual/curvature.md)

[^R0076]: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation (2010), p. 6, 7
[^R0273]: Form-Free Metal Shaping Using Additive Sheet Forming (ASF): Experimental Curvature Analysis and Surrogate Models for Thin Steel Sheets (), p. 6, 7
