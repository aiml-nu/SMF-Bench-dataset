---
type: Defect
title: burr height
description: Burr height is the height of the burr formed along a sheared edge, growing with punch wear and sensitive to clearance and friction path, and it is a weaker edge-quality indicator for AHSS than for mild steel.
tags:
- burr height
- shearing
- punch wear
- clearance
- AHSS
- edge quality
sources:
- id: R0515
  resource: /references/R0515.md
  title: Analysis of the Influence of Blanking Clearance on the Wear of the Punch, the Change of the Burr Size and the Geometry of the Hook Blanked in the Hardened Steel Sheet
- id: R0520
  resource: /references/R0520.md
  title: Cutting, Blanking, Shearing & Trimming (AHSS Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Burr height is the height of the burr formed along the sheared edge of a blank. It is a traditional edge quality measure. It grows with punch wear and depends strongly on clearance and the friction path. For AHSS it is less informative than for mild steel.

# Key facts

### Tool wear and sharpening
- Burr height increases with punch wear, and it can indicate which exploitation phase the punch is in [^R0515]
- For mild steel, burr height increases with tool wear and die clearance and is a reasonable sharpening indicator [^R0520]
- For the AHSS grades tested, burr height did not increase with hits [^R0520]
- Burr along the straight edge becomes more irregular as punch wear increases [^R0515]

### Clearance and edge geometry
- At 5% clearance the burr on the linear edge increased by 133% after 60,000 cuts [^R0515]
- The burr increase at 5% clearance stabilised between about 30,000 and 40,000 cuts and rose again toward 60,000 cuts [^R0515]
- The burr was larger on the rounded edge (radius 0.4 mm region) than on the straight edge, most strongly at 15% clearance [^R0515]

### Material dependence
- For conventional mild and HSLA steels, practice targeted burr height below about 10% of metal thickness, slightly larger for thicker steel [^R0520]
- AHSS grades show less rollover and smaller burrs because of higher strength, so burr height alone is a weak indicator of AHSS edge quality [^R0520]

### Forming consequences
- Excessive burr on a conventional BH210 blank caused a global formability split in the draw die; the root cause was dull trim steels causing excessive work hardening [^R0520]

# Practical guidance
- Use burr height as a sharpening indicator for mild steel tooling, but do not rely on it alone for AHSS edge quality [^R0520]
- Keep burr height below about 10% of metal thickness for conventional mild and HSLA steels [^R0520]
- Keep trim steels sharp, since dull trim steels produced excessive burr and work hardening that led to a split [^R0520]

# Related concepts

- [tool wear](/tooling_equipment/tool-wear.md)
- [blanking clearance](/tooling_equipment/blanking-clearance.md)
- [friction path length](/tribology/friction-path-length.md)
- [cut edge quality](/quality_defects/cut-edge-quality.md)
- [die clearance](/tooling_equipment/punch-die-clearance.md)

[^R0515]: Analysis of the Influence of Blanking Clearance on the Wear of the Punch, the Change of the Burr Size and the Geometry of the Hook Blanked in the Hardened Steel Sheet (2019), p. 6, 9, 10, 14
[^R0520]: Cutting, Blanking, Shearing & Trimming (AHSS Guidelines) (2026), p. 2, 5, 9
