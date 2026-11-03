---
type: Defect
title: buckling
description: Buckling is a wrinkling-type instability of compressed thin regions in sheet and strip forming, arising in curving, roll forming, spinning, sandwich sheet forming and EMF cone forming.
tags:
- buckling
- wrinkling
- instability
- curving
- roll forming
- spinning
sources:
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0443
  resource: /references/R0443.md
  title: Formability and Damage in Electromagnetically Formed AA5754 and AA6111
- id: R0487
  resource: /references/R0487.md
  title: A review of spinning, shear forming and flow forming processes
- id: R0489
  resource: /references/R0489.md
  title: Roll Forming Handbook
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Buckling is a wrinkling-type instability in which compressed or unsupported thin regions of a sheet or strip waves or wrinkles during forming. It appears in several processes, including curving of sections, roll forming of strip, spinning, forming of multilayer sandwich sheets, and EMF forming of cones. It can limit the usable layer thickness or the minimum curving radius.

# Key facts

### Curving
- Buckling is the most frequent limiting factor when light-gauge products are curved, because the compressed inside flat areas wrinkle under curving roll and die pressure [^R0490]
- It limits the minimum curving radius [^R0490]
- Longitudinal stiffener ribs on the compressed inside surface reduce buckling and allow smaller curving radii [^R0490]
- Curving rolls should contact the full surface of the section rather than only a few points, because point contacts promote buckling [^R0490]
- Closer curving roll spacing reduces the buckling tendency but increases the required roll forces, since the bending moment equals the roll force times the roll distance [^R0490]
- Compressed flanges tend to buckle; this can be minimized by adding a stiffener bend or rib to the flange, or by enveloping the flange in the curving rolls [^R0490]
- Elastic outside pressure rolls made of rubber or urethane can minimize buckling caused by holes and notches [^R0490]

### Roll forming
- The horizontal vector of bending forces pushes the strip inward toward the center; the shorter the bent leg and the larger the width-to-thickness ratio of the unsupported flat center, the greater the buckling tendency [^R0489]
- If the center support prevents downward buckling, the sheet can buckle upward, so additional top support may be needed on the center part [^R0489]

### Spinning
- Buckling is one of the most frequent spinning defects, arising when diameter is reduced without sufficient radial tension and tangential compression [^R0487]
- It is avoided by inducing radial tensile and tangential compressive stress progressively over several passes [^R0487]

### Sandwich sheets and EMF
- Thin inner layers in sandwich sheets tend to buckle during forming, which limits the usable layer thickness [^R0406]
- Buckling was observed in all EMF-formed parts and is currently attributed to the indentation produced by the vacuum hole; cones formed at 34 degrees showed indentation but no buckling [^R0443]

# Practical guidance
- Use longitudinal stiffener ribs on the compressed inside surface to reduce buckling [^R0490]
- Ensure curving rolls contact the full section surface rather than a few points [^R0490][^R0489]
- Add stiffener bends or ribs to compressed flanges, or envelop flanges in the curving rolls [^R0490]
- Use elastic rubber or urethane outside pressure rolls where holes and notches cause buckling [^R0490]
- Avoid buckling in spinning by inducing radial tension and tangential compression over several passes [^R0487]

# Related concepts

- [sandwich sheet forming](/plasticity/sandwich-sheet-forming.md)
- [vacuum hole](/tooling_equipment/vacuum-hole.md)
- [spinning](/process_design_simulation/spinning.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [center support](/tooling_equipment/center-support.md)
- [duplex mill](/tooling_equipment/duplex-mill.md)
- [minimum curving radius](/springback_residual/minimum-curving-radius.md)
- [curving](/plasticity/curving.md)
- [curving shoe](/tooling_equipment/curving-shoe.md)
- [web crippling](/formability_failure/web-crippling.md)

[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 118
[^R0443]: Formability and Damage in Electromagnetically Formed AA5754 and AA6111 (2004), p. 3
[^R0487]: A review of spinning, shear forming and flow forming processes (2003), p. 5, 6
[^R0489]: Roll Forming Handbook (2005), p. 31
[^R0490]: Roll Forming Handbook (2005), p. 17, 18, 19, 20
