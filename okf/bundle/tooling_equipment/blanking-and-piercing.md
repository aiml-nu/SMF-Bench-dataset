---
type: Operation
title: blanking and piercing
description: Punch-and-die shearing process that cuts blanks or holes from sheet, governed by clearance, hole size and tool placement.
tags:
- blanking
- piercing
- shearing
- die clearance
- punch and die
- nickel alloys
sources:
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0415
  resource: /references/R0415.md
  title: Forming of Nickel and Cobalt Sheet Alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Blanking and piercing are shearing operations in which a punch and die separate a portion of sheet through plastic shearing followed by fracture. Blanking produces the cut-out part as the product, while piercing produces holes or perforations. The tooling arrangement depends on which piece is kept. [^R0138][^R0412]

# Key facts

### Tooling arrangement
- For flat blanks, a punch is used and the shear is placed in the die. [^R0138]
- When piercing and the cut-out is scrapped, the shear is placed on the punch and the die is left flat. [^R0138]

### Clearance
- For holes and curved patterns, clearance is about 10% of overall thickness for press blanking, which is 5% per side. [^R0138]
- Punch-to-die clearance per side should be 3 to 5% of stock thickness for thin material and 5 to 10% for material thicker than 3.2 mm. [^R0415]
- Die clearance is a key design parameter because it controls whether a clean cut is achieved. [^R0412]

### Hole size and spacing
- Minimum piercing hole diameter is about 1.5t for 0.46 to 0.86 mm sheet and 1t for 3.97 mm sheet, where t is thickness. [^R0415]
- For stainless steel, the hole diameter should exceed the sheet thickness by at least one gauge size to avoid tool failure. [^R0138]
- Spacing between holes should be at least half the hole diameter. [^R0138]

### Nickel alloys
- Shear load on nickel alloys ranged from 113 to 131% of that for low-carbon steel in production shearing. [^R0415]
- Shear strength of nickel alloys in double shear averages about 65% of tensile strength under ideal conditions. [^R0415]

### Lubrication and edge condition
- Lubrication or strippable films reduce power requirements and improve tool life in blanking and piercing. [^R0138]
- The edge of a blanked sheet undergoes localized hardening. [^R0412]
- The operation is used for sizing rather than shaping. [^R0412]

# Practical guidance
- Place the shear on the die for flat blanks and on the punch when the cut-out is scrap. [^R0138]
- Keep clearance near 5% per side for press blanking of holes and curved patterns. [^R0138]
- Apply lubrication or strippable films to lower power needs and extend tool life. [^R0138]
- For stainless steel, make holes at least one gauge size larger than the thickness and space them at least half a hole diameter apart. [^R0138]

# Related concepts

- [punch deflection](/quality_defects/punch-deflection.md)
- [distortion](/quality_defects/distortion.md)
- [tool life](/tooling_equipment/tool-life.md)
- [clearance](/tooling_equipment/clearance.md)
- [shearing](/tooling_equipment/shearing.md)
- [lubricant](/tribology/lubricant.md)
- [tool design](/tooling_equipment/tool-design.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 43, 44
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 5, 6
[^R0415]: Forming of Nickel and Cobalt Sheet Alloys (2006), p. 6
