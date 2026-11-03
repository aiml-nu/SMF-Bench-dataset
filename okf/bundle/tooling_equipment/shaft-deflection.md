---
type: Phenomenon
title: shaft deflection
description: Bending of roll shafts under forming loads, which limits formable width and thickness and must be controlled through shaft design and operating limits.
tags:
- roll forming
- shaft deflection
- roll shafts
- bearings
- tooling design
- forming loads
sources:
- id: R0489
  resource: /references/R0489.md
  title: Roll Forming Handbook
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Shaft deflection is the bending of roll shafts under forming forces. It increases with roll center-to-center distance and can change the product cross-section or permanently bend the shafts. It limits the formable width and strip thickness and must be kept within limits through shaft design and setup.

# Key facts

### Load and support configuration
- A cantilevered shaft deflects about four times more than the same shaft supported at both ends under the same load [^R0489]
- Cantilevered (outboard) shafts deflect more than shafts supported at both ends, so outboard mills are used mainly for thinner material and edge-only forming [^R0491]
- Through-shaft duplex mills deflect less than cantilevered shafts, which permits forming thicker or higher strength material than duplex mills with the same shaft diameter [^R0489]
- Moving the operator-side stand closer to the drive-side stand reduces shaft deflection, which allows narrower but thicker or higher strength material to be roll formed [^R0489]

### Factors affecting deflection
- Shaft deflection depends on shaft diameter, distance between bearings, material thickness and yield strength, number of bends per station, distance of bend lines from bearings, forming type (air bending or coining) and the roll gap [^R0491]
- Forming forces bend the shafts and increase deflection at the middle of the shaft; excessive bending changes product cross-section, especially for long roll spaces [^R0489]
- Forming a too-strong material on rolls designed for mild steel can cause shafts to deflect too much and damage equipment [^R0491]

### Shaft sizing
- Shaft diameter selection depends on roll space, yield strength and thickness; for example, doubling the factor for a stretched groove raised the required diameter from 3.0 to 3.5 in. at 48 in. roll space [^R0489]
- A larger shaft diameter reduces deflection but raises tool weight (roughly with the square of diameter), bearing and head sizes and mill price [^R0491]

### Consequences
- Excessively high forces can bend shafts permanently, and permanently bent shafts change product dimensions at every revolution [^R0489]
- Forcing one end of a shaft up or down exerts undue pressure on the bearings and leads to bearing failure [^R0491]

# Practical guidance
- Limited-strength crossbars or calibrated strength screws, springs or pneumatic/hydraulic cylinders can protect shafts from permanent bending [^R0489][^R0491]
- Keep forming loads within limits suited to the shaft diameter, roll space and material strength [^R0489][^R0491]
- Prefer through-shaft or supported-both-ends designs when forming thicker or higher strength material [^R0489][^R0491]

# Related concepts

- [cantilevered mill](/tooling_equipment/cantilevered-mill.md)
- [through-shaft duplex mill](/tooling_equipment/through-shaft-duplex-mill.md)
- [standard mill](/tooling_equipment/standard-mill.md)
- [yield strength](/plasticity/yield-strength.md)
- [roll space](/tooling_equipment/roll-space.md)
- [forming force](/process_design_simulation/forming-force.md)
- [shoulder alignment](/tooling_equipment/shoulder-alignment.md)
- [springback](/springback_residual/springback.md)
- [roll forming mill](/tooling_equipment/roll-forming-mill.md)

[^R0489]: Roll Forming Handbook (2005), p. 27, 28, 34, 44, 45, 48
[^R0491]: Roll Forming Handbook (2005), p. 109, 120, 178
