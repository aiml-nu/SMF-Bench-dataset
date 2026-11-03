---
type: Test Method
title: limiting dome height test
description: A stretching formability test in which a hemispherical punch deforms a clamped sheet blank until fracture, used to obtain forming limit data.
tags:
- formability
- stretching
- forming limit curve
- punch test
- sheet metal
- strain path
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0446
  resource: /references/R0446.md
  title: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The limiting dome height test is a stretch forming test in which a punch deforms a clamped sheet blank until fracture. It is generally used to evaluate the forming limit curve through stretching operations [^R0412]. Draw beads and varied specimen widths can be used to generate a range of strain paths [^R0446]. It is regarded as a standard formability test that correlates well with press performance [^R0578].

# Key facts

### Test setup
- The IN718 study used a sub-size 50 mm hemispherical punch in a 100-ton double-action hydraulic press with a load cell and LVDT, with a mirror below the die to watch for necking [^R0446].
- The sheet is clamped first in the press, then the punch deforms it up to fracture [^R0412].

### Strain path control
- Specimens of 100 x 100 mm, 80 mm and 60 mm wide rectangles, and Hasek geometries were used to change the strain path; 40 mm wide specimens failed at the draw bead [^R0446].
- An equi-biaxial strain path was approached using lubrication with polyethylene sheet and hydraulic oil [^R0446].

### Failure and endpoint
- Failure in the test was indicated by a drop in load [^R0446].
- The test is often stopped just before fracture when the material necks before fracturing [^R0412].

### Correlation with press performance
- Among formability tests such as tensile, limiting dome height, and Erichsen/Olsen cup tests, the limiting dome height test has shown good correlation with press performance [^R0578].

# Equations
No equations are given in the source notes.

# Practical guidance
- Stop the test just before fracture when the material necks before fracturing [^R0412].
- Use lubrication with polyethylene sheet and hydraulic oil to approach an equi-biaxial strain path [^R0446].

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [stretch forming](/plasticity/stretch-forming.md)
- [fracture forming limit diagram](/formability_failure/fracture-forming-limit-diagram.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [draw bead](/tooling_equipment/draw-bead.md)
- [osu formability test](/testing_characterisation/osu-formability-test.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 302, 304
[^R0446]: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components (2017), p. 3, 4
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 38, 39
