---
type: Test Method
title: limit dome height test
description: Hemispherical punch stretch test in which a clamped sheet is deformed until necking or fracture so that circle-grid limit strains can be measured for constructing the forming limit curve.
tags:
- forming limit
- dome test
- limit strain
- stretch forming
- circle grid
- necking
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The limit dome height test is a stretch-forming test that uses a hemispherical punch to deform a clamped sheet until localized necking or fracture occurs. Circle grid strains are measured near the neck to determine limit strains for constructing the forming limit curve. The test is generally applicable to sheets of about 0.5 to 3 mm thickness.[^R0412]

# Key facts

### Test setup
- The hemispherical punch has a radius of about 50.8 mm.[^R0412]
- A blank holder and draw bead clamp the sheet circumferentially so it cannot slide into the die, forcing stretching under the punch.[^R0412]

### Strain paths
- Strain paths are varied by changing the width of rectangular specimens while keeping the length constant.[^R0412]
- Narrow strips give negative minor strain, wide strips approach balanced biaxial stretching, and intermediate widths give plane strain.[^R0412]

### Measurement
- The punch is stopped when localized necking becomes visible, and circle grid strains near the neck are then measured.[^R0412]
- Circle grids of about 2.5 mm diameter give more accurate local strains than 10 mm circles.[^R0412]
- ASTM standards quote strain accuracy of about plus or minus 2.5 percent strain.[^R0412]

### Lubrication
- Lubrication moves the fracture location closer to the punch nose.[^R0412]
- Lubrication does not change the forming limit curve; it changes only the strain path followed to reach it.[^R0412]

# Equations
- Major true strain: $\epsilon_1 = \ln(l/l_0)$, where $l$ is the current and $l_0$ the initial length of the grid circle along the major direction.[^R0412]
- Minor true strain: $\epsilon_2 = \ln(w/w_0)$, where $w$ is the current and $w_0$ the initial width of the grid circle along the minor direction.[^R0412]

# Practical guidance
- Use circle grids of about 2.5 mm diameter rather than 10 mm circles for more accurate local strains.[^R0412]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [draw bead](/tooling_equipment/draw-bead.md)
- [strain path](/formability_failure/strain-path.md)
- [lubrication](/tribology/lubrication.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 144, 146, 147, 148, 149, 150
