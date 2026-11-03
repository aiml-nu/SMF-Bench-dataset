---
type: Operation
title: laser assisted incremental forming
description: Laser assisted incremental forming is a thermally assisted incremental sheet forming variant in which a laser heats the local tool-sheet contact zone to improve formability.
tags:
- incremental forming
- laser assisted
- warm forming
- formability
- titanium
- magnesium
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Laser assisted incremental forming is a heat-assisted variant of incremental sheet forming (ISF) in which a laser heats the local tool-sheet contact zone, following the tool. The localised heating raises formability of hard-to-form sheets and enables warm forming of magnesium and titanium. The laser may be directed at the forming zone with optics that rotate around the tool.

# Key facts

### Heating and formability
- Laser heating gives a localised heat source with low heat loss and easily controlled temperature, and enables warm forming of magnesium alloys.[^R0405]
- Laser-assisted ISF improved formability and accuracy of sheets, including titanium parts.[^R0405]
- Dynamic local laser heating raised the wall angle of 0.5 mm 65Cr2 from 57 to 64 degrees and of 0.6 mm TiAl6V4 from 32 to 56 degrees.[^R0497]

### Laser configuration
- With the laser on the same side as the tool, optics rotate the beam around the tool; the focus position is set by a rotation angle relative to the X-axis, computed in CAM.[^R0447]
- Laser heating on the same side as the tool gave no formability gain for Ti grade 2, although TiAl6V4 improved.[^R0497]

### Outlook
- Local heat support and in-process hardening options are expected to extend SPIF accuracy to more complex shapes, though generic planning solutions are not yet demonstrated.[^R0447]

# Practical guidance
- Choose the laser setup according to material: the same-side tool-following laser gave a formability gain for TiAl6V4 but not for Ti grade 2.[^R0497]
- Set the laser focus position through the rotation angle relative to the X-axis, computed in CAM.[^R0447]

# Related concepts

- [forming limit](/formability_failure/forming-limit.md)
- [joule heating incremental forming](/rate_temperature/joule-heating-incremental-forming.md)
- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [formability](/formability_failure/formability.md)
- [maximum wall angle](/formability_failure/maximum-wall-angle.md)
- [hot incremental forming](/rate_temperature/hot-incremental-forming.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 27, 44
[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 15, 25
[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 13
