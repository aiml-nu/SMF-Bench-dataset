---
type: Equipment
title: tool diameter
description: Diameter of the hemispherical forming tool in incremental sheet forming, which governs forces, formability, accuracy and surface finish.
tags:
- incremental forming
- spif
- tool geometry
- formability
- forming force
- accuracy
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tool diameter is the size of the hemispherical or ball-shaped forming stylus used in single point incremental forming (SPIF). It is treated in the notes as a dominant process parameter that influences forming forces, formability, geometric accuracy, pillow effect and surface finish. Its effect is interrelated with sheet thickness and vertical step size.

# Key facts

### Forces
- Larger tool diameter increases the maximum axial force because the tool-sheet contact zone grows [^R0405]
- Increasing tool size raises process forces in SPIF [^R0447]
- Larger tool diameters increase forming forces substantially [^R0492]
- No significant effect of tool diameter on deformation energy was found [^R0405]

### Formability
- Smaller tool radius generally increases formability in incremental forming [^R0405]
- Increasing tool size reduces formability in SPIF [^R0447]
- In SPIF, a decrease in tool diameter increases the maximum achievable forming angle [^R0447]
- The ratio of sheet thickness to tool diameter governs whether necking precedes fracture [^R0447]
- Ball tools give better formability than hemispherical head tools [^R0405]

### Accuracy and pillow effect
- Smaller tool diameter improves geometrical accuracy and reduces the pillow effect [^R0405]
- Smaller tool diameters and pitch size improve geometric accuracy relative to the target geometry [^R0492]

### Surface finish and step size
- Larger tool diameters can improve surface finish and allow larger vertical step sizes without degrading surface quality [^R0492]

### Other
- Tool diameter, incremental depth and material type/thickness are typically the most significant factors for formability, geometric accuracy and surface finish [^R0447]
- Tool sizes used in reported work vary: a 25.4 mm highly polished freely rotating tool was used for a commercial solar oven cavity, and tools of 11 mm and 12.7 mm were used in other trials [^R0492]

# Practical guidance
- Use a smaller tool diameter when formability, geometric accuracy or pillow reduction is the priority [^R0405][^R0447][^R0492]
- Use a larger tool diameter when higher surface finish or larger vertical step size is desired, accepting higher forming forces [^R0492]
- Prefer ball-shaped tools over hemispherical head tools when formability is the priority [^R0405]

# Related concepts

- [pillow effect](/quality_defects/pillow-effect.md)
- [forming force](/process_design_simulation/forming-force.md)
- [forming time](/rate_temperature/forming-time.md)
- [formability](/formability_failure/formability.md)
- [maximum forming angle](/formability_failure/maximum-forming-angle.md)
- [necking](/formability_failure/necking.md)
- [surface roughness in incremental forming](/quality_defects/surface-roughness-in-incremental-forming.md)
- [part accuracy](/quality_defects/part-accuracy.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 55, 58, 59, 69, 71
[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 3, 5, 6, 13
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 13, 19, 20, 22
