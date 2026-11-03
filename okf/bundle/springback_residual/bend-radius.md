---
type: Property
title: bend radius
description: The inside radius of curvature of a bend, which controls cracking risk, springback and the minimum formable radius and is limited by material properties, temper and tooling.
tags:
- bending
- bend radius
- springback
- minimum radius
- sheet metal
- tooling
aliases:
- bending radius
sources:
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
- id: R0173
  resource: /references/R0173.md
  title: An Engineers' Guide to Sheet Metal Bending
- id: R0180
  resource: /references/R0180.md
  title: 'Design Tips for Sheet Metal Bending: Best Techniques and Practices'
- id: R0203
  resource: /references/R0203.md
  title: How to use a Slip Roller and Roll Sheet Metal
- id: R0225
  resource: /references/R0225.md
  title: 'Sheet Metal Bending: Definition, Purpose, How It Works, Advantages, and Examples'
- id: R0250
  resource: /references/R0250.md
  title: Using the Slip Roll Former
- id: R0253
  resource: /references/R0253.md
  title: What Is Sheet Metal Gauge?
- id: R0391
  resource: /references/R0391.md
  title: A Closed Form Solution for Predicting Springback in Bending of Beams Including Hardening Effect
- id: R0395
  resource: /references/R0395.md
  title: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The bend radius is the radius of curvature measured on the inside of a bend, set by the tool or roll radius. It governs outside-fiber strain, permanent set, springback and cracking risk. The minimum attainable radius depends on material properties, temper, thickness and grain direction.

# Key facts

### General relationships
- Stresses in bent elements must exceed the yield point to produce permanent deformation; small bend radii give large outside-fiber strain that sets the shape with minimum springback.[^R0491]
- Bending to a large radius leaves stress only barely above yield, so the elastic-to-permanent strain ratio is high and springback is large.[^R0491]
- Bending to a radius of about 80 times thickness gives a total outside-fiber strain of roughly 0.8%, which is too small to produce permanent deformation.[^R0491][^R0491]
- When bend radius decreases, strain in the bent material increases.[^R0397]
- Minimum bend radius is determined by the material's mechanical properties and its thickness.[^R0397]
- Thicker materials generally have a larger minimum bend radius, so tight bends are better made on thinner sheet.[^R0173]
- Thick material needs more bending force and larger bend radii than thin material.[^R0253]
- Thin 18 gauge sheet is described as easy to bend, while 14 gauge is stronger but less bendable.[^R0253]
- As a rule, the bend radius should be equal to or greater than the material thickness.[^R0225]
- Springback increased with bending radius in the studied U-bending simulations.[^R0395]
- Bending stretches the outer surface and compresses the inner surface, so corners are rounded on both sides.[^R0173]

### Minimum radius by material
- Minimum internal bend radius is about 1 times sheet thickness for most ductile metals and about 1.5 times for harder materials to prevent cracking.[^R0180][^R0180]
- Sharp or zero-radius bends concentrate stress and often cause cracking, particularly in stainless steels.[^R0180]
- Radius should be at least 1.5 times thickness for U-profile inner bends in high-strength alloys to reduce cracking risk.[^R0180]
- Minimum bending radius ratios from the guide table: uncoated steel up to 45,000 psi yield r:t of 0 to 2; steel up to 80,000 psi yield about 4 to 5; HSLA 140,000 psi about 4 to 5; aluminum up to 20,000 psi r:t of 0 to 1.[^R0491]
- For annealed steel the minimum bend radius is 0.5 times the sheet thickness, and for Cu ETP it is 0.25 times the sheet thickness.[^R0402]
- Austenitic stainless steel: a 180° free bend over 0.5t is a common acceptance criterion for annealed standard grades, independent of rolling direction.[^R0138]
- Austenitic stainless steel: minimum free bend radius rises with work hardening: annealed standard grades 0.5t, HPASS 1.0t, and work hardened standard grades 0.5–1.0t (quarter hard), 1.0t (half hard) and 3.0t (full hard).[^R0138]
- Austenitic stainless steel press brake forming: minimum radius is 0.5–1.5t for annealed standard grades, 1–2t for quarter hard, 2.5–4t for half hard and 4–6t for full hard material.[^R0138]

### Grain direction
- For annealed steel, bend radii of at most two times the sheet thickness are acceptable when the bend axis is within 45 degrees of the grain direction and the bend angle is up to 135 degrees.[^R0402]
- Bends of 135 to 180 degrees with bend radius up to two times thickness and bend axis within 45 degrees of grain direction are rejected; the designer must increase the radius, reduce the bend angle, or rotate the bend axis beyond 45 degrees from the grain.[^R0402]
- Bend axes perpendicular to the grain (45 to 90 degrees) are acceptable at bend radii up to two times thickness for annealed steel.[^R0402]

### Springback and overbending
- Overbending is required to reach a 90 degree bend in high strength steels, because springback of such materials can be as high as 25 degrees per 90 degree bend.[^R0491]
- Tool radius and final part radius differ due to springback, so the final radius must be predicted.[^R0485]
- Formed bend radius closely follows the printed tool nose radius for the 1 mm and 2 mm tools, with low scatter, implying tool deviations could be compensated.[^R0550]
- For the 3 mm tool the formed radius differed from the tool radius with larger scatter, attributed to elastic deflection.[^R0550]

### Beam and strain relations
- The radius of curvature can be obtained from surface strain and thickness, so loaded and unloaded radii follow from their surface strains.[^R0391]
- The beam theory assumes proportional strain across thickness, valid when the cross-section is much smaller than the radius, typically less than one tenth.[^R0391]
- The analysis considered surface strains not exceeding 5%, beyond which anti-clastic effect becomes pronounced.[^R0391]

### Roll forming
- Coil-processing lines use large diameter rolls because permanent longitudinal curvature of the strip must be avoided.[^R0491]
- Outside of the bend is in tension and inside is compressed transverse to the roll forming direction; magnitude depends on the thickness/bend radius ratio and the material's mechanical properties.[^R0490]
- In roll forming a smaller radius-to-thickness ratio can often be achieved than the minimum given by press-type bending tests.[^R0490]
- Sheet steel bent by the roll forming process is generally no more than about 6 mm thick.[^R0225]
- The radius produced by rolling depends on the rear roller position; tighter radii need the rear roller raised further.[^R0203][^R0203]
- Bend radius is reduced by raising the forming roller in small amounts over several passes rather than in one large step, which avoids rushing and excess forming.[^R0203]
- If a specified bend radius is not attainable, it must be raised with the customer or product designer before roll design and blank size calculation begin.[^R0490]

### Other
- Using equal radii for all bends on a part simplifies tooling setup and reduces cost.[^R0173]
- For the airfoil leading edge with a 3.5 inch spar radius, the sheet must be rolled as close to 3.5 inches as the machine allows, using the maximum curvature setting.[^R0250]
- A flat strip of about 5/8 inch should be left at each edge so the bend ends before the trailing edge line and the material does not peel away into the flat.[^R0250]
- A sharp inside radius is not good in bending; a larger inside radius is recommended.[^R0485]

# Equations
- Loaded radius from surface strain: $R=\frac{h}{2\varepsilon_o}$, and final springback radius: $R_F=\frac{h}{2\varepsilon_f}$, where $R$ is loaded radius, $R_F$ is final radius, $\varepsilon_o$ is loaded surface strain, $\varepsilon_f$ is unloaded surface strain and $h$ is beam depth.[^R0391]
- Total outside-fiber elongation: $e=\frac{a_o}{2 r_n}\times 100\%$, where $a_o$ is distance of outside fiber from neutral axis and $r_n$ is bending radius at neutral axis.[^R0491]
- Outside fiber distance: $a_o=(1-k)t$, where $k$ is bending factor and $t$ is thickness.[^R0491]
- Neutral axis bending radius: $r_n=r_i+kt$, where $r_i$ is inside radius and $k$ is bending factor.[^R0491]

# Practical guidance
- Use a larger inside radius rather than a sharp one, and keep the radius at or above sheet thickness, with larger multiples for hard or high-strength materials.[^R0225][^R0485][^R0180]
- Where the bend axis lies within 45 degrees of the grain direction on annealed steel, respect the two-times-thickness limit or rotate the bend axis.[^R0402]
- Predict the final radius after springback and compensate tool radius accordingly.[^R0485][^R0550]
- Confirm the specified radius is attainable before roll design; raise it with the customer or designer if not.[^R0490]
- In roll forming, reduce the radius gradually by raising the forming roller over several passes.[^R0203]

# Related concepts

- [springback](/springback_residual/springback.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)
- [minimum bend radius](/formability_failure/minimum-bend-radius.md)
- [press brake bending](/tooling_equipment/press-brake-bending.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [material thickness](/process_design_simulation/material-thickness.md)
- [cracking](/quality_defects/cracking.md)
- [k-factor](/springback_residual/k-factor.md)
- [forming roller](/tooling_equipment/forming-roller.md)
- [slip roller](/tooling_equipment/slip-roller.md)
- [sheet metal bending](/plasticity/sheet-metal-bending.md)
- [slip roll former](/tooling_equipment/slip-roll-former.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 37, 38
[^R0173]: An Engineers' Guide to Sheet Metal Bending (), p. 10, 20
[^R0180]: Design Tips for Sheet Metal Bending: Best Techniques and Practices (), p. 17, 18, 32
[^R0203]: How to use a Slip Roller and Roll Sheet Metal (), p. 1
[^R0225]: Sheet Metal Bending: Definition, Purpose, How It Works, Advantages, and Examples (2023), p. 2
[^R0250]: Using the Slip Roll Former (), p. 4, 5, 6
[^R0253]: What Is Sheet Metal Gauge? (), p. 7, 8
[^R0391]: A Closed Form Solution for Predicting Springback in Bending of Beams Including Hardening Effect (2009), p. 2, 4
[^R0395]: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation (2016), p. 4
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 1, 2
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 64
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 27, 29
[^R0490]: Roll Forming Handbook (2005), p. 61
[^R0491]: Roll Forming Handbook (2005), p. 61, 62, 63
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 101
