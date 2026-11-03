---
type: Test Method
title: swift cup test
description: The Swift cup test is a standard deep drawability test in which a circular blank is drawn into a cup by a flat-bottomed cylindrical punch to determine the limiting draw ratio.
tags:
- sheet metal
- deep drawing
- swift cup test
- limiting draw ratio
- drawability
- formability test
sources:
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0381
  resource: /references/R0381.md
  title: An Analysis of Wrinkling in the Swift Cup Test
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Swift cup test is a deep drawing test in which a circular flat sheet blank is drawn into a cup by a cylindrical punch. Its principal objective is to determine the limiting drawing ratio. It is the most widely used simulative test for deep drawability. The test is performed without a draw bead.[^R0381][^R0327][^R0412]

# Key facts

### Test setup
- The standard Swift flat-bottomed cup test uses a 50.8 mm diameter flat-bottomed punch.[^R0327]
- A flat-bottom punch is used with no draw bead.[^R0412]
- The flange is the sheet portion between die and blankholder, and it is drawn into the cup wall.[^R0381][^R0412]

### Limiting draw ratio
- The limiting draw ratio (LDR) is the ratio of maximum blank diameter to punch diameter.[^R0327]
- Equivalently, it is the largest ratio of blank radius to punch radius drawable without fracture.[^R0381]

### Process behaviour
- Cup height can be estimated by equating initial and final sheet volume.[^R0412]
- Too low blank holding force causes flange wrinkling from in-plane compression.[^R0412]
- Too high blank holding force causes fracture at the punch profile corner.[^R0412]

# Equations
- Percentage reduction: $\text{Reduction}\% = \frac{D-d}{d}\times 100$, where $D$ is the blank diameter and $d$ is the punch diameter.[^R0412]

# Practical guidance
- Blank holding force must be controlled: low force risks flange wrinkling, high force risks fracture at the punch profile corner.[^R0412]

# Related concepts

- [limiting draw ratio](/formability_failure/limiting-draw-ratio.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)
- [flange](/tooling_equipment/flange.md)

[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 59
[^R0381]: An Analysis of Wrinkling in the Swift Cup Test (1980), p. 1
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 162
