---
type: Phenomenon
title: neutral axis
description: The neutral axis is the imaginary line or layer in a bent sheet where bending strain and stress are zero and length is unchanged; its position depends on whether bending is elastic or plastic and on applied tension.
tags:
- bending
- neutral axis
- strain
- springback
- sheet metal
- bend allowance
aliases:
- neutral axis in bending
sources:
- id: R0068
  resource: /references/R0068.md
  title: Springback
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0360
  resource: /references/R0360.md
  title: Finite Element Analysis of Sheet Metal Forming Process
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0563
  resource: /references/R0563.md
  title: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The neutral axis is the imaginary line or layer through the sheet thickness where bending strain and stress are zero, so its length is unchanged by bending. Material on the inside of this plane is compressed and material on the outside is stretched. Its position depends on the bending regime and on any applied tension.

# Key facts

### Location
- In elastic bending, the neutral axis stays halfway through the sheet thickness, with the outside in tension and the inside in compression [^R0360]
- In pure moment bending without tension, the neutral axis is at mid-thickness [^R0563][^R0412][^R0068]
- Once bending becomes plastic, the neutral axis moves toward the concave side of the bend, so tensile strain exceeds compressive strain [^R0360]
- Generally the neutral axis lies 0.3t to 0.5t from the inside of the bend, where t is sheet thickness [^R0397]
- The neutral line lies about 0.445 times the metal thickness from the inside radius [^R0192]
- The neutral axis lies between the tensile outer surface and the compressive inner surface of a bend [^R0485]
- Under applied sheet tension the neutral axis shifts away from the centre toward one side [^R0068]

### Shift during bending
- The bend area becomes 10 to 15 percent thinner after bending, which moves the neutral line toward the radius centre [^R0192]
- During curving the neutral axis moves closer to the inside of the curve, and the actual outside elongation is larger than the theoretical value calculated from the neutral axis radius [^R0490]
- For a rectangular flat bar curved edgewise, the neutral axis is theoretically in the middle but in reality moves toward the inside as the inside thickens [^R0490]

### Strain and stress
- Strain is zero at the neutral axis and increases linearly with distance from it toward the outer surfaces [^R0151]
- Stress and strain are zero on the neutral axis [^R0403][^R0412]
- The length of the mid surface stays unchanged during unloading in bending without tension because strain there is zero [^R0412]

### Notes on disagreement
- Sources differ on whether the neutral axis is at mid-thickness or offset: mid-thickness applies to elastic or pure bending without tension, while the 0.3t to 0.445T offset applies to plastic bending [^R0360][^R0397][^R0192]

# Equations
- Distance of the neutral axis from the inside surface of the bend: $d_{n} \approx 0.445\,T$ where $d_{n}$ is the distance and $T$ is material thickness [^R0192]
- Length of the neutral axis through the bend: $A_{b(neutral)} = \frac{2\pi \alpha (R + t/2)}{360^\circ}$ where $A_{b(neutral)}$ is the length in mm, $\alpha$ is the bend angle in degrees, $R$ is the bend radius in mm and $t$ is thickness in mm [^R0403]

# Practical guidance
- Use the neutral axis length, computed from bend angle, bend radius and half thickness, to determine the stretched length of the bend [^R0403]
- For calculation the neutral axis is often assumed at the centre of the material, although it is actually slightly toward the radius centre [^R0192]

# Related concepts

- [bend allowance](/springback_residual/bend-allowance.md)
- [springback](/springback_residual/springback.md)
- [bending strain](/plasticity/bending-strain.md)
- [bend radius](/springback_residual/bend-radius.md)
- [k-factor](/springback_residual/k-factor.md)
- [bending](/plasticity/bending.md)
- [sheet tension](/springback_residual/sheet-tension.md)
- [minimum bend radius](/formability_failure/minimum-bend-radius.md)
- [bending without tension](/plasticity/bending-without-tension.md)
- [curving](/plasticity/curving.md)
- [minimum curving radius](/springback_residual/minimum-curving-radius.md)

[^R0068]: Springback (2006), p. 2, 8
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 40
[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 52, 55
[^R0360]: Finite Element Analysis of Sheet Metal Forming Process (2009), p. 2, 3
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 1
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 218, 232
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 204, 207, 211
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 29
[^R0490]: Roll Forming Handbook (2005), p. 13, 14, 15
[^R0563]: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2
