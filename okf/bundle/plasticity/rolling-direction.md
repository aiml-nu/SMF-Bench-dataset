---
type: Property
title: rolling direction
description: Orientation of a sheet's specimens or die features relative to the rolling direction, which can affect skid line severity, test layout and measured flow behaviour.
tags:
- rolling direction
- anisotropy
- skid lines
- nakajima test
- flow curves
- sheet orientation
sources:
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0427
  resource: /references/R0427.md
  title: Investigation of the thermo-mechanical properties of hot stamping steels
- id: R0514
  resource: /references/R0514.md
  title: Criteria for Predicting Skid Line by Simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Rolling direction is the orientation of the sheet relative to its rolling process, used to define specimen layout and test orientation. It is treated as a source of anisotropy in some work, but in other tests the flow curves at different orientations agreed closely. The notes report that its effect on skid lines was experimentally observed but not reproduced in simulation.

# Key facts

### Skid lines
- Skid lines were more severe when the die fillet centreline was parallel to the rolling direction (sheet at 90 degrees to rolling), giving higher roughness than 0 degree specimens[^R0514]
- Simulation showed almost no difference with rolling direction, so the simulation cannot capture this experimentally observed effect, which is attributed to fibre orientation effects on microstructure[^R0514]

### Specimen layout
- Specimens are oriented by the weakest rolling direction for the Nakajima configuration and cut parallel to the rolling direction for plane-strain specimens[^R0293]

### Flow behaviour
- Flow curves at 0°, 45° and 90° to the rolling direction agreed closely at 500, 650 and 800 °C, so rolling direction was not considered in later tests[^R0427]

# Practical guidance
- Specimens are oriented by the weakest rolling direction for the Nakajima configuration[^R0293]
- Cut plane-strain specimens parallel to the rolling direction[^R0293]

# Related concepts

- [nakajima test](/testing_characterisation/nakazima-test.md)
- [plane-strain tensile test](/testing_characterisation/plane-strain-tensile-test.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [22MnB5](/hardening_microstructure/22mnb5.md)
- [skid line](/quality_defects/skid-line.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [planar anisotropy](/plasticity/planar-anisotropy.md)

[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 4
[^R0427]: Investigation of the thermo-mechanical properties of hot stamping steels (2006), p. 3
[^R0514]: Criteria for Predicting Skid Line by Simulation (2017), p. 11, 19
