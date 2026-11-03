---
type: Process
title: punching
description: Punching is a shearing operation in which a punch is forced through sheet metal or plate into a die to cut holes or cutouts, with the removed slug treated as scrap.
tags:
- punching
- shearing
- holes
- punch and die
- sheet metal
- roll forming
sources:
- id: R0139
  resource: /references/R0139.md
  title: 'Chapter 17: Cold Forming Metal Sheet (Modern Metalworking)'
- id: R0141
  resource: /references/R0141.md
  title: 'Metalforming Design Handbook: Cost Effective Design Principles'
- id: R0179
  resource: /references/R0179.md
  title: 'Description for 3542: Machine Tools, Metal Forming Types'
- id: R0226
  resource: /references/R0226.md
  title: 'Sheet Metal Fabrication: Process, Hazards, and Safe Work Practices'
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
- id: R0493
  resource: /references/R0493.md
  title: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I)
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Punching is a shearing operation in which a punch is forced through sheet metal, plate or other material into a die to create holes or cutouts. The removed piece is a slug that is scrap, and the surrounding sheet is the product[^R0490][^R0493][^R0328]. It is performed on punch presses, punching machines and ironworkers[^R0139][^R0179].

# Key facts

### Process and terminology
- Punching removes a part of the material by shearing, and the removed slug is scrap; in blanking the slug is the product instead[^R0490][^R0139].
- Punching is sometimes incorrectly called piercing; piercing uses special punches that form a hole and flange it without creating a slug[^R0490]. Other sources use piercing to describe a punching operation that punches holes, with the removed material as scrap[^R0139].
- Punching and notching can be completed in either loose or tight line configurations on roll forming lines, and blanking is not used on roll forming lines[^R0490].
- Hole cutting method (punching, milling, wire-EDM) affects measured hole expansion ratio[^R0509].

### Quality
- Punching gives a consistent hole diameter without work-hardening the material, which matters for fatigue resistance in high-stress aircraft areas[^R0328].
- Punching produces clean, burr-free holes without distortion, preserving material strength[^R0328].
- Punching is described as producing clean holes without work-hardening the surrounding material[^R0328][^R0328].
- Punch-to-die clearance is critical for clean cuts and minimal burr formation[^R0328].
- Punching is preferred in the automotive industry for making holes, and it induces a sheared region that can propagate fracture through the full sheet thickness[^R0509].

### Hole size and tolerance
- Hole diameter should not be less than the stock thickness for economical punching; smaller holes usually need drilling and deburring, which is slower[^R0141].
- Punched holes can be held to about plus or minus 0.002 in. on the punch side, piercing about 25 to 30 percent of thickness[^R0141].
- Holes needing machine finish can be punched undersize, then drilled and reamed[^R0141].
- Adding the word thru to a hole callout implies reaming, adding two operations (reaming and chamfer) to part cost[^R0141].
- Maximum hole size with legs up is determined by the clearance between punch and product[^R0491].
- Maximum hole size with legs down is restricted by the die size, which must fit between the legs[^R0491].
- Distances between holes punched by a properly designed rotary unit are uniform within tight tolerance, but changing the spacing is difficult and complex[^R0491].
- Minimum distance from a hole to the cut edge can be influenced by pick-up pin size and product stiffness, and a punch in the cutoff die is limited by minimum die blade thickness[^R0491].
- Piercing holes in roll formed sections can be done before forming (prepunching), after forming (postpunching) or with rotary units[^R0490][^R0491].

### Efficiency
- Punching is efficient for repetitive features such as mounting holes[^R0226].

# Equations
- Hole diameter should be at least the stock thickness $d \ge t$, where $d$ is hole diameter and $t$ is stock thickness[^R0141].
- Punched hole tolerance about $\pm 0.002$ in. on the punch side, with piercing depth about $0.25$ to $0.30\,t$, where $t$ is material thickness[^R0141].

# Practical guidance
- Successful punching requires correct punch and die selection, appropriate clearance, and workpiece alignment to minimise burr formation, distortion and tool wear[^R0328].
- Before cycling a punch, match die clearance to material thickness, and check punch and die alignment by lowering the ram slightly to confirm no interference[^R0328].
- After punching, check holes for size, position and burrs, deburr if needed, and measure hole diameter and centre-to-centre spacing[^R0328].
- Small holes and webs are limited by stock thickness and material strength[^R0328].

# Related concepts

- [shearing](/tooling_equipment/shearing.md)
- [blanking](/tooling_equipment/blanking.md)
- [piercing](/tooling_equipment/piercing.md)
- [die clearance](/tooling_equipment/punch-die-clearance.md)
- [notching](/tooling_equipment/notching.md)
- [web width](/process_design_simulation/web-width.md)
- [hole ratio to stock thickness](/process_design_simulation/hole-ratio-to-stock-thickness.md)
- [blanked edge](/quality_defects/blanked-edge.md)
- [press](/tooling_equipment/press.md)
- [burr](/quality_defects/burr.md)
- [punching tonnage](/tooling_equipment/punching-tonnage.md)
- [perforating](/tooling_equipment/perforating.md)

[^R0139]: Chapter 17: Cold Forming Metal Sheet (Modern Metalworking) (), p. 4, 5
[^R0141]: Metalforming Design Handbook: Cost Effective Design Principles (2007), p. 11, 12
[^R0179]: Description for 3542: Machine Tools, Metal Forming Types (), p. 2
[^R0226]: Sheet Metal Fabrication: Process, Hazards, and Safe Work Practices (), p. 4
[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 249, 250, 252, 253
[^R0490]: Roll Forming Handbook (2005), p. 2, 4
[^R0491]: Roll Forming Handbook (2005), p. 73, 74
[^R0493]: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I) (2009), p. 9, 10
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 1, 6
