---
type: Property
title: bending force
description: Bending force is the force required to bend (and unbend) sheet metal, which rises with material strength, width and thickness and depends on die geometry.
tags:
- bending
- force
- sheet metal
- die geometry
- tensile strength
- springback
sources:
- id: R0253
  resource: /references/R0253.md
  title: What Is Sheet Metal Gauge?
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0457
  resource: /references/R0457.md
  title: Application of the bending-under-tension friction test to coated sheet steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Bending force is the force needed to bend a sheet or strip around a punch and die. It scales with the material's ultimate tensile strength, the sheet width and the square of the thickness, and is inversely related to the lever arm set by the die geometry. In roller or strip-drawing contexts it is the force needed to bend and unbend the strip over a roller. [^R0402][^R0403][^R0457]

# Key facts
### Dependencies
- Bending force depends on material strength, part size and thickness, and the clearance between punch and die. [^R0402]
- Bending force increases with ultimate tensile strength, sheet width and thickness, and decreases as the die opening dimension increases. [^R0403]
- Thick sheet requires more bending force, so bendability decreases as thickness increases. [^R0253]

### Bend constant and bending factor
- Bend constant K equals 0.333 for wiping dies, 0.667 for U-dies and 1.33 for V-dies. [^R0402]
- The bending factor is 1.33 for V-bending and 0.33 for edge bending. [^R0403]

### Worked examples
- A 3 mm sheet 45 mm wide with 500 MPa ultimate tensile strength and a 26 mm die opening in edge bending needs about 857 N. [^R0403]
- On electrogalvanized steel, bending force was 0.85 kN against a pulling force of 11.34 kN; ignoring bending force changed the friction coefficient from about 0.16 to about 0.21. [^R0457]

### Roller bending contribution
- The bending contribution is larger for thicker sheet and smaller roller radius. [^R0457]
- For a 12.7 mm roller the thickness effect was negligible. [^R0457]
- The bending contribution contributes significantly to the measured pulling force and must be removed before calculating friction. [^R0457]

# Equations
- $F = K S w t^2 / L$, where $F$ is the bending force, $K$ the bend constant, $S$ the ultimate tensile strength, $w$ the sheet width at the bend, $t$ the sheet thickness, and $L$ the lever length. [^R0402]
- $L = r_1 + c + r_2$, where $L$ is the lever length, $r_1$ the punch corner radius, $c$ the die clearance and $r_2$ the die corner radius. [^R0402]
- $F = K_{bf}\,\sigma_{UTS}\,w\,t / D$, where $F$ is the bending force (N), $K_{bf}$ the bending factor (1.33 V-bending, 0.33 edge bending), $\sigma_{UTS}$ the ultimate tensile strength (MPa), $w$ the sheet width (mm), $t$ the thickness (mm) and $D$ the die opening (mm). [^R0403]

# Practical guidance
- When measuring friction in roller or strip-drawing tests, subtract the bending and unbending force over the roller from the measured pulling force before calculating the friction coefficient. [^R0457]
- Note that the two equations give different thickness and die dependencies (t^2 over lever length versus t over die opening); the notes do not reconcile them, so select the form matching the die type. [^R0402][^R0403]

# Related concepts

- [sheet thickness](/quality_defects/sheet-thickness.md)
- [bend radius](/springback_residual/bend-radius.md)
- [bending die](/tooling_equipment/bending-die.md)
- [bending](/plasticity/bending.md)
- [V-bending](/springback_residual/v-bending.md)
- [edge bending](/plasticity/edge-bending.md)
- [bending-under-tension friction test](/testing_characterisation/bending-under-tension-friction-test.md)
- [capstan equation](/tribology/capstan-equation.md)
- [friction coefficient](/tribology/friction-coefficient.md)

[^R0253]: What Is Sheet Metal Gauge? (), p. 8
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 259
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 223, 224, 235
[^R0457]: Application of the bending-under-tension friction test to coated sheet steels (1992), p. 3
