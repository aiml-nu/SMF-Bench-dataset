---
type: Test Method
title: draw bead test
description: Friction test that draws a strip over draw-bead rollers or pins to measure pulling and clamping forces and derive the coefficient of friction.
tags:
- draw bead test
- friction
- coefficient of friction
- sheet metal
- draw bead
- friction testing
sources:
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The draw bead test is a friction test in which a strip is pulled through a draw bead formed by rollers or pins. It measures pulling and clamping forces, and by drawing the sheet over fixed and rotating rollers it separates deformation resistance from frictional resistance. It was developed by Nine to model friction at the draw bead, which provides material flow resistance around the blank perimeter.[^R0473]

# Key facts

### Test principle
- Drawing the sheet over a set of rotating rolls minimizes frictional resistance, allowing deformation resistance to be separated from friction.[^R0473]
- The coefficient of friction can be calculated from the difference between pulling force with fixed rollers and with freely rotating rollers, divided by pi times the normal (clamping) force, when the middle roller wrap angle is 180 degrees.[^R0473]

### Influencing and measurement factors
- Metallic sheets with higher surface roughness parameter Ra show a lower coefficient of friction.[^R0473]
- The side clearance between counter-samples should be about twice the sheet thickness, with an additional margin (0.77 mm for 0.8 mm sheet).[^R0473]
- Conventional draw bead simulation tests give only an average coefficient of friction over the pressure range; pressure-dependent friction can be modelled with a second-order polynomial of pressure using simulated contact pressure maps.[^R0473]
- Measuring friction from repeated drawing forces with fixed and rotating counter-samples gives large scatter; a draw bead test with a piezoelectric torque transducer on the tool radius measures friction directly.[^R0473]

# Equations
- $\mu = \frac{F_F - F_R}{\pi \cdot N_F}$ is the coefficient of friction for a 180 degree wrap, where $\mu$ is the coefficient of friction, $F_F$ is the pulling force with fixed rollers, $F_R$ is the pulling force with freely rotating rollers, and $N_F$ is the normal clamping force.[^R0473]
- $\mu = \frac{\sin\alpha}{2a}\,\frac{P_F - P_R}{N_F}$ is the coefficient of friction for an arbitrary wrap angle, where $\alpha$ is a quarter of the contact angle on the middle roller, $P_F$ and $P_R$ are the fixed and rotating roller forces, $a$ is a geometric parameter, and $N_F$ is the normal force.[^R0473]

# Related concepts

- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [bending under tension test](/testing_characterisation/tension-bending-test.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)

[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 20, 21, 22
