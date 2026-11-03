---
type: Property
title: k-factor
description: The K-factor is a dimensionless ratio locating the neutral axis within sheet thickness, used to compute bend allowance, setback and springback compensation.
tags:
- k-factor
- neutral axis
- bend allowance
- springback
- sheet metal bending
- flat pattern
aliases:
- bend factor
- k factor
sources:
- id: R0173
  resource: /references/R0173.md
  title: An Engineers' Guide to Sheet Metal Bending
- id: R0180
  resource: /references/R0180.md
  title: 'Design Tips for Sheet Metal Bending: Best Techniques and Practices'
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0248
  resource: /references/R0248.md
  title: 'Ultimate Guide to Metal Bending Tools: DIY and Commercial Options'
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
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
The K-factor is a dimensionless ratio that locates the neutral axis within the sheet thickness, measured from the inner surface of a bend. A value of 0.5 places the neutral axis at mid-thickness. Fabricators use it to calculate springback, bend allowances and setback, and to compensate bends when tighter tolerances are needed [^R0180][^R0173]. It is not a universal constant; it depends on material, hardness, bend radius and bending method [^R0248].

# Key facts

### Definition and location
- The K-factor is the ratio between the neutral axis position and the total sheet thickness [^R0180][^R0485].
- It is a ratio giving the position of the neutral axis measured from the inner surface of the bend [^R0248][^R0485].
- The K-factor is typically between 0 and 0.5 [^R0213].

### Dependence on material and geometry
- K-factor should be increased for more ductile materials such as copper and brass [^R0180].
- Soft materials and sharp bends push the neutral axis toward the inside surface, lowering the K-factor [^R0180].
- Harder materials move the neutral axis toward the inside, giving a smaller K-factor; softer materials move it outward [^R0248].
- A single universal K-factor such as the 0.447 CAD default is a misconception; the K-factor varies with material type, hardness, bend radius and air versus bottom bending [^R0248].
- For air bending with radius R at most T, K-factor is about 0.36 to 0.45 depending on material, lowest for aluminum 5082 and highest for steel S235/S355/DC01 [^R0180].
- A larger K-factor is used for bending angles above 120 degrees to compensate for material elongation [^R0180].
- The bend factor increases with the ratio Ri/t, rising from about 0.23 at Ri/t 0.1 to about 0.5 at Ri/t 10 [^R0402].

### Lookup by bend angle
- The K-factor is looked up in a K chart for the bend angle; it is 0.41421 for a 45 degree bend and 2.4142 for a 135 degree bend [^R0192].
- The K-factor is 1 for a 90 degree bend; for other angles it is read from a K chart of values between 0 and 180 degrees, or calculated as the tangent of half the bend angle [^R0192].

### Typical values in practice
- For beginners a simplified K-factor of 0.44 can be used for a quick flat pattern estimate [^R0248].
- A k value of 0.33 was used in a worked roll design example with thickness 0.20 [^R0490].

### Roll design
- The k factor is an input to computer-aided roll design together with mill data and maximum material thickness [^R0490].

# Equations
- $K = \frac{t}{T}$ where $t$ is the distance from the inner surface to the neutral axis and $T$ is the sheet thickness [^R0485][^R0213].
- $K = \tan(\theta/2)$ where $\theta$ is the bend angle; used when no K chart is available [^R0192].

# Related concepts

- [bend allowance](/springback_residual/bend-allowance.md)
- [neutral axis](/plasticity/neutral-axis.md)
- [bend radius](/springback_residual/bend-radius.md)
- [bend deduction](/springback_residual/bend-deduction.md)
- [setback](/springback_residual/setback.md)
- [springback](/springback_residual/springback.md)
- [constant arc bending radius](/process_design_simulation/constant-arc-bending-radius.md)
- [blank size calculation](/process_design_simulation/blank-size-calculation.md)

[^R0173]: An Engineers' Guide to Sheet Metal Bending (), p. 22
[^R0180]: Design Tips for Sheet Metal Bending: Best Techniques and Practices (), p. 6, 7
[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 52, 53, 62
[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 43
[^R0248]: Ultimate Guide to Metal Bending Tools: DIY and Commercial Options (), p. 18, 20
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 253
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 29
[^R0490]: Roll Forming Handbook (2005), p. 145, 146
