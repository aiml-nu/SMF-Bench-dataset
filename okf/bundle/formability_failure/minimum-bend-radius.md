---
type: Property
title: minimum bend radius
description: The smallest bend radius, usually expressed relative to sheet thickness, that can be formed without cracking, set by material ductility, thickness, temper and grain direction.
tags:
- bending
- minimum radius
- ductility
- cracking
- sheet metal
- springback
sources:
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0228
  resource: /references/R0228.md
  title: 'Sheet Metal Forming: Process & Application'
- id: R0232
  resource: /references/R0232.md
  title: 'Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless'
- id: R0234
  resource: /references/R0234.md
  title: Sheet Metal Roller (ring roller demonstration)
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0360
  resource: /references/R0360.md
  title: Finite Element Analysis of Sheet Metal Forming Process
- id: R0426
  resource: /references/R0426.md
  title: Forming of Titanium and Titanium Alloys
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The minimum bend radius is the smallest inside radius a sheet can be bent to without cracking or weakening on the outer surface of the bend. It is usually expressed as a multiple of material thickness and depends on ductility, alloy, thickness, temper and grain direction. Values are typically taken from manufacturer charts. [^R0192][^R0360][^R0152]

# Key facts

### General limits
- The minimum bend radius is the radius at which a crack appears on the outer surface of the bend. [^R0360]
- As bend radius decreases, tensile strain on the outside and thinning increase until cracking can occur. [^R0360]
- Too small a bend radius stresses and strains the metal, may weaken it, and may cause cracking; the minimum depends on material, thickness and temper. [^R0192]
- A too-small bend radius can cause outside cracks or require excessive force. [^R0213]
- Minimum bend radius relative to thickness is related to the ductility of the metal, measured as reduction in area in a uniaxial tensile test. [^R0152]

### Steel
- Low carbon and IF steel can be bent with zero inside radius, while 80,000 to 100,000 psi yield cold worked steel needs r = 4t. [^R0490]
- Higher strength steels up to 220,000 psi can generally be formed with an inside radius of about four times thickness. [^R0490]
- A rule of thumb gives about 1 times thickness for mild steel and 2 to 3 times thickness or more for harder materials. [^R0213]
- Rule of thumb: 1x thickness for mild steel and 1.5x thickness for stainless steel. [^R0228]
- Annealed sheet can be bent to a radius about equal to its thickness, while stainless steel needs a fairly large bend radius. [^R0192]
- At 16 gauge (1.519 mm) for 90 degree bends, typical minimum inside radii are 1.5 mm for mild steel and 2.3 mm for stainless steel. [^R0232]

### Aluminum
- Heat-treated and cold-worked aluminum alloys stand very little bending without cracking, while soft alloys form easily but are not strong enough for primary structure. [^R0192]
- For 0.040-inch 2024-T3 aluminum, the minimum allowable bend radius is 0.16 inch (5/32 inch). [^R0192]
- Aluminum tends to crack if bent too sharply and usually needs a larger minimum bend radius than steel. [^R0213]
- At 16 gauge, the typical minimum inside radius for aluminum is 3.0 mm. [^R0232]

### Titanium
- Minimum cold bend radii for annealed or solution-treated titanium range from about 1.5t for ASTM grade 4 to about 6t for Ti-8Mn, depending on alloy and thickness. [^R0426]
- Ti-15V-3Cr-3Sn-3Al can be bent cold to about 2t, and Ti-6Al-4V requires about 4.5t to 5t. [^R0426]
- CP grade 2 needs about 2.0 to 2.5 times thickness. [^R0426]
- Hot-brake forming of Ti-6Al-4V works well when bend radius is three times thickness or larger. [^R0426]

### Grain direction and edge effects
- When bending parallel to the rolling direction on aluminum and stainless steel, the minimum radius should be increased by 50 percent because cracking risk rises. [^R0232]
- Rough sheared edges with burrs can start edge cracks on the compression side of a bend, and cracks may propagate 0.5 to 1.5 in. from the edge. [^R0490]

### Process and tooling
- Roll forming can usually use the same or a smaller bend radius than press brake forming. [^R0490]
- On a ring roller, the smallest achievable bend radius is limited by the diameter of the smallest top roller and cannot be tighter than that diameter. [^R0234]
- Rectangular cutout corners should have a radius of at least 1/2 inch to reduce corner cracking. [^R0192]

### Ductility-based prediction
- For less ductile materials (reduction of area below 0.2), the ratio follows the first equation below. [^R0327]
- For ductile materials (reduction of area above 0.2), the ratio follows the second equation below because the neutral radius shifts in tight bends. [^R0327]

# Equations
- $\frac{R_m}{t} = \frac{1}{2q} - 1$ for $q<0.2$, where $R_m$ is the minimum bend radius, $t$ is thickness and $q$ is reduction of area at fracture. [^R0327]
- $\frac{R_m}{t} = \frac{(1-q)^2}{2q-q^2}$ for $q>0.2$, where $R_m$ is the minimum bend radius, $t$ is thickness and $q$ is reduction of area. [^R0327]

# Practical guidance
- Use manufacturer charts for the alloy, thickness and temper, since the minimum radius depends on these. [^R0192][^R0152]
- Use a radius larger than the recommended minimum for stainless steel and titanium. [^R0192]
- Use a corner radius of 2 to 3 times material thickness to avoid stress concentration. [^R0228]
- Increase the minimum radius by 50 percent when bending parallel to the rolling direction on aluminum and stainless steel. [^R0232]
- Deburr sheared edges on the compression side to avoid edge cracks. [^R0490]

# Related concepts

- [bending](/plasticity/bending.md)
- [ductility](/formability_failure/ductility.md)
- [cracking](/quality_defects/cracking.md)
- [bend allowance](/springback_residual/bend-allowance.md)
- [relief hole](/formability_failure/relief-hole.md)
- [forming](/formability_failure/forming.md)
- [outside bend cracking](/quality_defects/outside-bend-cracking.md)
- [material thickness](/process_design_simulation/material-thickness.md)
- [mild steel](/economics_sustainability/mild-steel.md)
- [stainless steel](/hardening_microstructure/stainless-steel.md)
- [aluminum](/plasticity/aluminum.md)
- [grain direction](/formability_failure/grain-direction.md)

[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 22
[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 54, 74
[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 20, 33, 35, 38
[^R0228]: Sheet Metal Forming: Process & Application (), p. 9
[^R0232]: Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless (2026), p. 8
[^R0234]: Sheet Metal Roller (ring roller demonstration) (), p. 1
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 44
[^R0360]: Finite Element Analysis of Sheet Metal Forming Process (2009), p. 2, 3
[^R0426]: Forming of Titanium and Titanium Alloys (2006), p. 9, 11
[^R0490]: Roll Forming Handbook (2005), p. 173
