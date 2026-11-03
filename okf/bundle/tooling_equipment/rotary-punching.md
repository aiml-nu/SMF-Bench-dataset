---
type: Process
title: rotary punching
description: Rotary punching cuts holes or slots in a continuously moving strip using synchronized punch and die rolls within a roll forming line.
tags:
- rotary punching
- roll forming
- punching
- tooling
- burrs
- sheet metal
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Rotary punching cuts holes or slots in a continuously moving strip using rotating punch and die rolls synchronized with strip travel, avoiding a press feed. The rolls run at the same surface speed as the strip, so the punch enters the material at an angle that changes during punching. The roll diameter must be large relative to material thickness.

# Key facts

### Tooling and operation
- The upper roll carries the punches and the bottom roll carries the dies; the bottom die cavity is tapered so slugs fall out unaided. [^R0490]
- Rotary punch and die rolls run at the same surface speed as the strip, so the punch enters the material at an angle that changes during punching. [^R0490]
- Wrapping the strip around the die roll lets the punch enter later and gives slightly better accuracy. [^R0490]
- Punch length must be kept minimal; for regrinding, a shim equal to the grinding amount must be placed under each punch. [^R0490]

### Limitations
- Rotary punching is not recommended for small-diameter holes or narrow slots across the strip because of bending forces on the punches during entry and exit; narrow slots in the longitudinal direction may be considered. [^R0490]
- Smaller roll diameter relative to thickness increases interference between the non-involute punch and die profiles and the resulting problems. [^R0490]
- Rotary dies are less flexible than press dies and are usually limited to about 0.070 in. thickness. [^R0490]

### Comparison with press punching
- Rotary dies are less expensive than press dies, need no feeder, and can run up to 1000 ft/min. [^R0490]

### Burrs
- Rotary punching creates more burrs than ordinary punching, but the burr is flattened by roll pressure. [^R0490]
- Threading the strip so the burr faces up reverses burr direction. [^R0490]
- Burrs from rotary punching are often flattened by the forming rolls downstream, though heavier than press burrs. [^R0490]

### Tool life and maintenance
- Rotary punches usually have a long life, but occasional breakage is usually due to misalignment, so a quick-punch-replacement design is essential. [^R0490]
- Lubricant suited to roll forming is not necessarily the best lubricant for punching and may need to be changed for tool life. [^R0490]

### Roll diameter
- Roll diameter should be about 250 to 270 or even 300 times the mild steel thickness for full rotary punching, and 170 to 180 times for a slotted bottom die. [^R0490]
- Driving diameter is approximated by roll diameter plus twice material thickness. [^R0490]

# Equations
- $D \approx 250\,t$, approximate roll diameter $D$ for rotary punching of mild steel of thickness $t$ (the notes give $D$ about 250 to 270 $t$). [^R0490]
- $D_{roll}=\frac{\pi \cdot P}{n}$, where $P$ is roll perimeter (hole pitch times number of punches), $n$ is the number of punches, and $D_{roll}$ is roll diameter. [^R0490]

# Practical guidance
- Keep punch length to a minimum and use a shim equal to the grinding amount under each punch when regrinding. [^R0490]
- Use a quick-punch-replacement design to limit downtime from breakage caused by misalignment. [^R0490]
- Choose a lubricant for punching separately from the roll forming lubricant if tool life requires it. [^R0490]
- Avoid small-diameter holes and narrow cross-strip slots; consider longitudinal narrow slots instead. [^R0490]
- Use roll diameters well above the thickness multiple (about 250 to 300 t for full punching, 170 to 180 t for slotted bottom die). [^R0490]

# Related concepts

- [burr](/quality_defects/burr.md)
- [die clearance](/tooling_equipment/punch-die-clearance.md)
- [punching](/tooling_equipment/punching.md)
- [roll diameter](/tooling_equipment/roll-diameter.md)

[^R0490]: Roll Forming Handbook (2005), p. 33, 34, 35, 36, 37, 38
