---
type: Defect
title: lubricant film breakdown
description: Failure of the lubricant film at the tool-workpiece interface, leading to galling or pick-up, detected by torque changes and visible tool damage.
tags:
- lubrication
- friction
- galling
- pick-up
- tribology
- sheet metal forming
sources:
- id: R0460
  resource: /references/R0460.md
  title: Bending Under Tension Test with Direct Friction Measurement
- id: R0468
  resource: /references/R0468.md
  title: Environmentally benign tribo-systems for metal forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Lubricant film breakdown is the loss of separation between tool and workpiece when the interface conditions exceed the lubricant's capability, typically when the interface temperature rises beyond the lubricant's limit. It results in galling or pick-up on the tool surface [^R0460][^R0468]. It is reflected in rising or fluctuating torque and is seen as material transfer onto the tool [^R0460].

# Key facts

### Detection
- Online, breakdown appears as a steady increase in torque slope and fluctuations of the torque curve; visual inspection confirmed pick-up on tool pins [^R0460].

### Influence of back tension and speed
- At 160 MPa and 224 MPa back tension stress, pick-up was found on the tool pin, while at 32 MPa and 112 MPa no pick-up was seen with CR5 mineral oil [^R0460].
- Lower drawing speed (10 mm/s) led to pick-up, while at 100 and 150 mm/s the torque slope stayed close to zero, indicating stable lubrication [^R0460].

### Temperature and sliding
- In the strip reduction test, the tool heats up with sliding length and the lubricant film eventually breaks down; pre-heating the tool causes earlier breakdown [^R0468].
- In deep drawing the maximum temperature occurs in the die radius region, where lubricant film breakdown normally occurs if lubrication is insufficient [^R0468].

# Practical guidance
- Monitor torque slope and torque curve fluctuations as online indicators of breakdown, and confirm by inspecting tool pins for pick-up [^R0460].
- Avoid low drawing speed (10 mm/s in the tested case), which led to pick-up, and avoid high back tension stresses (160 and 224 MPa in the tested case) [^R0460].

# Related concepts

- [galling](/tribology/galling.md)
- [pick-up](/quality_defects/pick-up.md)
- [torque](/testing_characterisation/torque.md)
- [limits of lubrication](/tribology/limits-of-lubrication.md)
- [stick-slip](/tribology/stick-slip.md)
- [interface temperature](/rate_temperature/interface-temperature.md)

[^R0460]: Bending Under Tension Test with Direct Friction Measurement (2006), p. 4, 8
[^R0468]: Environmentally benign tribo-systems for metal forming (2010), p. 7, 9
