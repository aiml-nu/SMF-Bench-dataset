---
type: Operation
title: wipe bending
description: Wipe bending is a flanging process in which a punch or blade wipes the protruding sheet edge against a die, or the sheet is clamped and bent by a punch, to form a short flange.
tags:
- sheet metal
- wipe bending
- flanging
- springback
- die radius
- clearance
sources:
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Wipe bending is a flanging process in which the sheet is bent around a die by a punch or blade that wipes along the edge, forcing the protruding sheet against a wiping die. It is also known as flanging and is preferred when the bent flange is relatively short compared with the rest of the sheet. [^R0397][^R0213]

# Key facts

### Process
- The sheet is clamped between die and blank holder, then the punch moves down to bend it and retracts rapidly once fully bent. [^R0397]
- Flange length is set by how far the material extends past the wiping die. [^R0213]
- Wipe bending is fast but can cause galling or scratches. [^R0213]

### Springback
- Springback in wipe bending is affected by hole type, die radius, pad force, sheet thickness, tooling geometry and lubrication. [^R0397]
- Clearance of 0.25 mm in wipe bending produced an additional angle change of about 0.48 degrees in the example part. [^R0397]

### Modelling and prediction
- Wipe bending FEA used a fixed 90 degree angle, thicknesses 1.5 to 3 mm, die radii 2 to 6 mm and a constant clearance of 0.25 mm. [^R0397]
- For ANN springback prediction, different training sets of the same size gave close prediction errors on similar test sets, verifying repeatability. [^R0397]

# Equations
None given in the notes.

# Practical guidance
- Prefer wipe bending when the flange is short relative to the sheet. [^R0397]
- Control lubrication and galling risk, since wipe bending can scratch the surface. [^R0213]

# Related concepts

- [springback](/springback_residual/springback.md)
- [die radius](/tooling_equipment/die-radius.md)
- [flange length](/process_design_simulation/flange-length.md)
- [galling](/tribology/galling.md)
- [artificial neural network](/process_design_simulation/artificial-neural-network.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [clearance](/tooling_equipment/clearance.md)

[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 10
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 2, 9, 10, 45, 56, 89, 92
