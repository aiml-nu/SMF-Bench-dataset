---
type: Operation
title: polishing
description: Abrasive finishing of a rotating or progressively graded surface to a smooth, fine finish that removes asperities and grinding grooves.
tags:
- polishing
- surface finish
- abrasive
- galling
- stainless steel
- nitriding
sources:
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
- id: R0461
  resource: /references/R0461.md
  title: Surface modification to improve friction and galling properties of forming tools
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Polishing is an abrasive finishing step that produces a smooth, reflective surface by progressively removing grinding grooves and roughness asperities. It is performed with successively finer grits, often alternating direction between steps. Its main role in forming tooling is reducing potential sites for material transfer and galling.

# Key facts

### Process and removal
- Polishing speed of about 5,000 feet per minute is ideal, using the highest speed the lathe can attain [^R0328]
- Stock removal during polishing is only 0.0002 to 0.0005 inches [^R0328]
- Oil with the abrasive gives a satin finish, while dry polishing gives a brighter finish [^R0328]
- Each next grit should be no more than twice the previous grit number (e.g. after grit 40, use no higher than grit 80) [^R0138]
- Alternating polishing direction by 90 degrees between grit changes makes it obvious when previous grinding marks are removed, avoiding appearance variations [^R0138]

### Galling and friction
- Polishing removes grinding grooves and roughness asperities, eliminating potential initiation sites for material transfer [^R0461]
- Polishing to Ra 0.10 micrometres after plasma nitriding restricted extensive adhesion under starved lubrication to loads above 500 N and extended the strokes before friction rose [^R0461]

### Post-nitriding need
- Post-nitriding polishing is needed because nitriding increases surface roughness [^R0461]
- Unground nitrided surfaces showed almost instantaneous stainless steel transfer [^R0461]

### Safety
- Loose clothing and jewelry must be removed before lathe operations to avoid serious injury [^R0328]

# Practical guidance
- Run the lathe at the highest speed it can attain, aiming for about 5,000 feet per minute [^R0328]
- Keep grit steps no more than a factor of two apart [^R0138]
- Alternate polishing direction by 90 degrees between grit changes to verify removal of earlier marks [^R0138]
- Polish nitrided tool surfaces to about Ra 0.10 micrometres to limit adhesion [^R0461]
- Remove loose clothing and jewelry before lathe work [^R0328]

# Related concepts

- [abrasive grit number](/quality_defects/abrasive-grit-number.md)
- [surface finish](/quality_defects/surface-finish.md)
- [buffing](/quality_defects/buffing.md)
- [lathe safety](/safety/lathe-safety.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [plasma nitriding](/tribology/plasma-nitriding.md)
- [galling](/tribology/galling.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 78
[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 151, 152
[^R0461]: Surface modification to improve friction and galling properties of forming tools (2006), p. 3, 4, 6, 7
