---
type: Equation
title: shearing force
description: Shearing force is the force needed to shear, blank or punch sheet, estimated from sheared length, thickness and the material's shear strength (often taken as 0.7 times ultimate tensile strength).
tags:
- shearing
- blanking
- punching
- shear strength
- press force
- sheet metal
aliases:
- shear force
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0410
  resource: /references/R0410.md
  title: 'Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
- id: R0489
  resource: /references/R0489.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Shearing force is the force required to cut sheet metal in blanking, punching or piercing operations, where a punch and die sever the material. It is estimated from the sheared length, the sheet thickness and the material's shear strength. Shear strength is used rather than yield or tensile strength, and it is commonly approximated from the ultimate tensile strength. [^R0403][^R0410][^R0151]

# Key facts

### Estimation basis
- Shear strength of most metals is approximated as 0.7 times the ultimate tensile strength in the shearing force calculation. [^R0403]
- Shear strength, not yield strength or tensile strength, must be used in the shearing force calculation, since shear and tensile strengths are not the same. [^R0410]
- Shear strength can be estimated as a percentage of tensile strength, and that percentage depends on material type and thickness. [^R0410]
- Clearance has little effect on the shearing force when there is no shear on the tooling, but insufficient clearance raises the peak force slightly. [^R0410]
- In shearing, the punch penetrates about one third of the sheet thickness before fracture, after which the part or slug separates. [^R0151]

### Worked examples
- A 5 mm thick titanium sheet with ultimate tensile strength 520 MPa and an 80 mm cut needs about 145.6 kN shearing force. [^R0403]
- Cutting a 3 mm thick brass sheet of ultimate tensile strength 400 MPa over a 200 mm length requires about 168 kN. [^R0403]
- A 24 in. wide, 0.040 in. thick low carbon steel with 50,000 psi shear strength requires 48,000 lb (about 210 kN). [^R0489]

### Budget estimates
- For budget estimates on low carbon steel, multiply the sheared cross-section by 30 ksi to get force in tons; 415 MPa is used in metric. [^R0489]

# Equations
- $F=0.7\,T\,L\,UTS$: approximate shearing force, where $T$ is sheet thickness, $L$ is total length sheared and $UTS$ is ultimate tensile strength. [^R0151]
- $F_s = \tau\, t\, L = 0.7\,\sigma_{UTS}\, t\, L$: $F_s$ is shearing force (N), $\tau$ is shear strength (MPa), $\sigma_{UTS}$ is ultimate tensile strength (MPa), $t$ is thickness (mm) and $L$ is length of cut (mm). [^R0403]
- $F = L \cdot T \cdot S$: shearing force for any cut shape, where $L$ is sheared length, $T$ is material thickness and $S$ is shear strength (psi, in inches). [^R0410]
- $F = D \cdot T \cdot S$: punching force for a round hole, where $D$ is hole diameter, $T$ is thickness and $S$ is shear strength. [^R0410]
- $F = 2(A+B) \cdot T \cdot S$: punching force for a square or rectangular hole with base length $A$ and width $B$. [^R0410]
- $F = L \times t \times S$: $F$ is force (lb or kN), $L$ is sheared length (in or mm), $t$ is thickness (in or mm) and $S$ is shear strength (psi or MPa). [^R0489]

# Practical guidance
- Use shear strength rather than yield or tensile strength in the shearing force calculation. [^R0410]
- Use the sheared perimeter or cut length in the calculation, and use the press capacity estimate to size equipment. [^R0410][^R0151]

# Related concepts

- [ultimate tensile strength](/plasticity/ultimate-tensile-strength.md)
- [shear strength](/plasticity/shear-strength.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [shearing](/tooling_equipment/shearing.md)
- [blanking](/tooling_equipment/blanking.md)
- [piercing](/tooling_equipment/piercing.md)
- [shear angle](/tooling_equipment/shear-angle.md)
- [punch buckling](/tooling_equipment/punch-buckling.md)
- [press capacity](/tooling_equipment/press-capacity.md)
- [rake angle](/tooling_equipment/rake-angle.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 30
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 202, 206, 207
[^R0410]: Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 3, 4
[^R0489]: Roll Forming Handbook (2005), p. 65, 67
