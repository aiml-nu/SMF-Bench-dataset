---
type: Property
title: bend allowance
description: Bend allowance is the arc length of the neutral axis through a bend, added to flange lengths to compute the flat blank length of a bent sheet metal part.
tags:
- bend allowance
- flat pattern
- neutral axis
- blank length
- springback
- k-factor
sources:
- id: R0180
  resource: /references/R0180.md
  title: 'Design Tips for Sheet Metal Bending: Best Techniques and Practices'
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0199
  resource: /references/R0199.md
  title: 'How to Bend Sheet Metal: The Basics'
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0248
  resource: /references/R0248.md
  title: 'Ultimate Guide to Metal Bending Tools: DIY and Commercial Options'
- id: R0259
  resource: /references/R0259.md
  title: Model T26472Z/G4011Z/T26751Z 3-in-1 Sheet Metal Machine Owner's Manual
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0360
  resource: /references/R0360.md
  title: Finite Element Analysis of Sheet Metal Forming Process
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Bend allowance is the length of the neutral axis arc through a bend and represents the material consumed in forming the bend [^R0180][^R0213]. It is added to the measured flange lengths to obtain the flat or starting blank length [^R0248][^R0403]. Its value depends on bend angle, bend radius, sheet thickness and material type [^R0192][^R0259].

# Key facts

### Definition and use
- Bend allowance is the arc length along the neutral axis within a bend, used to convert a bent part to its flat length [^R0213][^R0485].
- Flat length equals the flange (leg) lengths plus the bend allowance [^R0248][^R0485].
- Starting blank length equals the total measured length plus the bend allowance [^R0403].
- For a 90 degree bend in 22-gauge mild steel, the typical bend allowance is about 0.050 in, so the starting blank must be about 0.050 in shorter than the desired outside length [^R0259].
- Total developed width equals the two flats plus the bend allowance; a closed bend has a smaller total developed width than an open bend [^R0192].
- Bend allowance is found by looking up the allowance for 1 degree of bend in a chart and multiplying by the total bend angle [^R0192].
- Before bending, the bend allowance for the specific metal should be determined by hand calculation, an online calculator or a reference chart; it is then used to mark the second bend line from the first bending line [^R0199].
- Bend allowance can be measured by bending scrap of the same material and comparing lengths before and after [^R0259].

### Factors affecting bend allowance
- Bend allowance depends on degree of bend, bend radius, metal thickness and type of metal [^R0192][^R0259].
- A softer material can be bent more sharply; a harder material needs a larger radius and gives a larger bend allowance [^R0192].
- For high-strength alloys such as 7075 and 316L, bend deduction is expected to be larger due to springback and stress accumulation [^R0180].
- The bend allowance is approximately the same before and after springback, so loaded and unloaded radii and angles satisfy a simple proportionality [^R0317].

### Neutral axis and K-factor
- For a larger bend radius the neutral axis lies approximately at half the sheet thickness [^R0402].
- Bend allowance is calculated from the bend angle and the neutral-axis radius, which depends on a bend factor and the inner radius [^R0402][^R0402].
- The bend factor is tabulated against inner radius to thickness ratio: about 0.23 for Ri/t of 0 and about 0.5 for Ri/t of 10, with intermediate values by interpolation [^R0402][^R0402].
- The stretching or K factor is 0.33 when bend radius is less than twice the thickness and 0.5 when the radius is at least twice the thickness [^R0403][^R0360].
- The neutral axis is assumed to move from mid-thickness toward the inside of the bend; the relocated distance from the inside surface is k times the thickness instead of 0.5 times [^R0490].
- Material thins at bend corners, but the empirical k factor still gives an accurate blank size under the assumption that straight element thickness does not change [^R0490].

### Worked examples
- Bend allowance for 45 degrees with 0.050 in material and 3/16 in radius is 0.165 in; for 135 degrees it is 0.496 in [^R0192].
- For a 0.040 in 2024-T3 U-channel with 0.16 in radius, the bend allowance for 90 degrees is about 0.27 in [^R0192][^R0192].
- In a worked L-beam example the bend allowance was 5.5 mm, so the blank for two 50 mm legs was 105.5 mm long [^R0403][^R0403].
- A 3.5 mm sheet with 4.6 mm bend radius and 70 degree bend angle has a bend allowance of about 7 mm [^R0403].

# Equations
- $BA = A \times \frac{\pi}{180} \times (R + K \times T)$, where $BA$ is bend allowance, $A$ is bend angle in degrees, $R$ inside bend radius, $K$ K-factor, $T$ sheet thickness [^R0180].
- $BA = \theta \times (R + K \times T)$, where $\theta$ is bend angle in radians, $R$ inside bend radius, $K$ K-factor, $T$ thickness [^R0213].
- $L_b = \alpha (R + K t)$, where $\alpha$ is bend angle in radians, $R$ bend radius, $K$ constant (0.33 for $R<2t$, 0.5 for $R>2t$), $t$ sheet thickness [^R0360].
- $A_b = \frac{2\pi \alpha (R + K_{ba} t)}{360^\circ}$, where $A_b$ is bend allowance (mm), $\alpha$ bend angle (deg), $R$ bend radius (mm), $t$ thickness (mm), $K_{ba}$ stretching factor (0.33 if $R<2t$, 0.5 if $R\geq 2t$) [^R0403].
- $BA = \frac{\varphi\pi}{180}(\xi t + R_i)$, where $\varphi$ bend angle, $\xi$ bend factor, $t$ sheet thickness, $R_i$ inner radius [^R0402][^R0402].
- $BA = (0.01743\,R + 0.0078\,T)\,N$, where $R$ bend radius, $T$ thickness, $N$ number of degrees of bend [^R0192].
- $BA = \frac{2\pi (R + \tfrac{1}{2}T)}{4}$ for a 90 degree bend, where $R$ inside bend radius, $T$ thickness [^R0192].
- $L_{flat} = L_1 + L_2 + BA$, where $L_1, L_2$ are leg lengths [^R0248].
- $L_{blank} = L_{outside} - BA$, where $L_{outside}$ is desired outside length [^R0259].
- $L_{blank} = L_{measured} + A_b$, where $L_{measured}$ is total measured flange length [^R0403].
- $B = (R_0 + \frac{t}{2})\alpha_0 = (R_1 + \frac{t}{2})\alpha_1$, where $R_0, R_1$ are bend radii before and after release, $\alpha_0, \alpha_1$ bend angles, $t$ thickness [^R0317].
- $R_n = R_i + kt$, where $R_n$ is effective neutral axis radius, $R_i$ inside bend radius, $k$ empirical factor, $t$ thickness [^R0490].

# Practical guidance
- Determine the bend allowance for the specific metal before bending, by calculation, online calculator or reference chart, and use it to mark the second bend line from the first [^R0199].
- If unsure, measure bend allowance by bending scrap of the same material and comparing lengths before and after bending [^R0259].
- Expect a larger bend deduction for high-strength alloys such as 7075 and 316L [^R0180].

# Related concepts

- [neutral axis](/plasticity/neutral-axis.md)
- [k-factor](/springback_residual/k-factor.md)
- [bend deduction](/springback_residual/bend-deduction.md)
- [bending](/plasticity/bending.md)
- [setback](/springback_residual/setback.md)
- [total developed width](/process_design_simulation/total-developed-width.md)
- [sheet metal bending](/plasticity/sheet-metal-bending.md)
- [springback](/springback_residual/springback.md)
- [relief hole](/formability_failure/relief-hole.md)
- [brake bending](/plasticity/brake-bending.md)
- [minimum bend radius](/formability_failure/minimum-bend-radius.md)
- [blank size](/process_design_simulation/blank-size.md)

[^R0180]: Design Tips for Sheet Metal Bending: Best Techniques and Practices (), p. 11, 12
[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 55, 56, 58, 62
[^R0199]: How to Bend Sheet Metal: The Basics (), p. 3
[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 44
[^R0248]: Ultimate Guide to Metal Bending Tools: DIY and Commercial Options (), p. 18
[^R0259]: Model T26472Z/G4011Z/T26751Z 3-in-1 Sheet Metal Machine Owner's Manual (2014), p. 23
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 447
[^R0360]: Finite Element Analysis of Sheet Metal Forming Process (2009), p. 2
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 251, 252, 253
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 224, 225, 236, 293, 294
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 29
[^R0490]: Roll Forming Handbook (2005), p. 102, 103
