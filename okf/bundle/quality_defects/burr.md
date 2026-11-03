---
type: Defect
title: burr
description: A ragged raised edge or sharp protrusion left on the sheared or punched side of a cut part, controlled by clearance, tooling condition and alignment.
tags:
- burr
- blanking
- shearing
- clearance
- tool wear
- deburring
sources:
- id: R0141
  resource: /references/R0141.md
  title: 'Metalforming Design Handbook: Cost Effective Design Principles'
- id: R0150
  resource: /references/R0150.md
  title: Metal stamping (Lecture 2)
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0222
  resource: /references/R0222.md
  title: Safety Tips for Fabricating Sheet Metal
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
- id: R0410
  resource: /references/R0410.md
  title: 'Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
- id: R0482
  resource: /references/R0482.md
  title: Mechanical servo press technology for metal forming
- id: R0493
  resource: /references/R0493.md
  title: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I)
- id: R0511
  resource: /references/R0511.md
  title: An experimental study for the effect of different clearances on burr, smooth-sheared and blanking force on aluminium sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A burr is a ragged, sharp raised edge left on the sheared or punched side of a blanked, sheared, or punched part or hole. It forms during every blanking operation and must be controlled in design and tooling. Burrs are usually removed by deburring in a later operation.

# Key facts

### Formation and influencing factors
- Burr forms on every blanking and its initial height grows with punch and die wear [^R0511]
- Softer materials flow more and produce taller burrs at the same clearance than harder materials [^R0511]
- Dull tools cause insufficient clearance as well as burrs [^R0410]
- After many parts, worn tool edges form a burr even at optimum clearance [^R0327]
- Raised edge formed where fracture starts above the cutting edge; it grows with excessive clearance and dull tools [^R0511][^R0410]
- Burr height rises as the number of parts produced increases [^R0511]
- Sharp external corners in punches or dies cause premature breakage, larger burrs and rougher edges at the corner area [^R0150]
- Roll-over at punched edges results from the punching process, material mechanical properties and die technique [^R0141]
- Dishing of blanked slugs increases with clearance and is more pronounced in softer materials [^R0410]

### Limits and specification
- Unless otherwise specified an acceptable burr can be 10% of stock thickness [^R0141]

### Effects on the part
- The sharp roots of a burr act as stress raisers and reduce measured tensile elongation [^R0327]
- Microcracks in the burr can grow in later forming or service [^R0327]
- Burrs around drilled holes must be removed so rivets or bolts fit snugly and do not scratch [^R0192]

### Safety
- Each cut exposes sharp edges and creates burrs that can slice a finger, so cut sheet metal is especially hazardous [^R0222]

# Practical guidance
- Choose proper die-punch clearance to reduce burrs [^R0493][^R0511]
- Minimise burr formation with correct punch and die selection, clearance and alignment in punching [^R0328]
- Resharpen dies and punches when burr exceeds a wear-based limit [^R0511]
- Design curled, folded or bent edges so the burr side is kept inside the bend [^R0150]
- In plate and sheet shearing, reversing the shearing direction twice prevents burr formation [^R0482]
- Remove burrs after punching or shearing with a deburring tool or file [^R0328]
- Burrs around drilled holes can be removed with a bearing scraper, countersink or larger drill bit rotated by hand [^R0192]

# Related concepts

- [shearing](/tooling_equipment/shearing.md)
- [punching](/tooling_equipment/punching.md)
- [bend fracture on burr side](/quality_defects/bend-fracture-on-burr-side.md)
- [blanking](/tooling_equipment/blanking.md)
- [shaving](/quality_defects/shaving.md)
- [sharp corner](/quality_defects/sharp-corner.md)
- [hole drilling](/testing_characterisation/hole-drilling.md)
- [sheet metal cutting](/process_design_simulation/sheet-metal-cutting.md)
- [edge cracking](/formability_failure/edge-cracking.md)
- [hole expansion test](/testing_characterisation/hole-expansion-test.md)
- [die clearance](/tooling_equipment/punch-die-clearance.md)
- [clearance](/tooling_equipment/clearance.md)

[^R0141]: Metalforming Design Handbook: Cost Effective Design Principles (2007), p. 14, 31
[^R0150]: Metal stamping (Lecture 2) (), p. 5, 10
[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 11
[^R0222]: Safety Tips for Fabricating Sheet Metal (), p. 3
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 30
[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 252, 253, 254
[^R0410]: Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 2, 8
[^R0482]: Mechanical servo press technology for metal forming (2011), p. 13
[^R0493]: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I) (2009), p. 7
[^R0511]: An experimental study for the effect of different clearances on burr, smooth-sheared and blanking force on aluminium sheet metal (2006), p. 2, 3
