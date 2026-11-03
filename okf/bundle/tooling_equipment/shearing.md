---
type: Process
title: shearing
description: Shearing is a cold mechanical cutting process in which a blade or punch and die separate sheet or plate along a straight or curved line by fracture, without chips or heat.
tags:
- sheet metal
- cutting
- shearing
- blade clearance
- burr
- punch force
sources:
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
- id: R0139
  resource: /references/R0139.md
  title: 'Chapter 17: Cold Forming Metal Sheet (Modern Metalworking)'
- id: R0144
  resource: /references/R0144.md
  title: Sheet Metal Working (Metal Forming Unit 4.1)
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0179
  resource: /references/R0179.md
  title: 'Description for 3542: Machine Tools, Metal Forming Types'
- id: R0259
  resource: /references/R0259.md
  title: Model T26472Z/G4011Z/T26751Z 3-in-1 Sheet Metal Machine Owner's Manual
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0426
  resource: /references/R0426.md
  title: Forming of Titanium and Titanium Alloys
- id: R0482
  resource: /references/R0482.md
  title: Mechanical servo press technology for metal forming
- id: R0493
  resource: /references/R0493.md
  title: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Shearing is a mechanical cutting operation that separates sheet and plate stock along a line by driving one blade or punch against a second blade or die, without chip formation, burning or melting. The applied shear stress must exceed the ultimate shear strength so the material fractures along the cut line. It is used to bring stock to a specified size or shape, and it is a cold process that avoids heat-affected zones.[^R0139][^R0152][^R0403][^R0493][^R0328]

# Key facts

### Process and edge quality
- Shearing is mechanical cutting without chip formation or burning/melting.[^R0152]
- Shearing produces straight, clean edges with little burr and is preferred over abrasive cutting in aircraft repair because it minimises heat-affected zones.[^R0328]
- Cold-cutting methods such as shearing preserve the mechanical properties of aerospace alloys, unlike grinding or torch cutting, which can cause heat stress and distortion.[^R0328]
- Shearing produces minimal or no kerf and virtually no material loss; typical tolerance quoted for shearing a rod is ±0.127 mm.[^R0403]
- Fracture and tearing start at the weakest point and spread to the next weakest location, leaving a rough and ragged edge.[^R0152]
- In shearing, cracks initiate at the punch and die edges, grow under load, meet, and propagate to fracture the sheet, leaving a rough fractured zone and a smooth burnished zone.[^R0493]
- Shearing removes a blank of required dimensions from a large sheet.[^R0493]
- Smooth sheared edges can be obtained by putting the metal into localized compression with a shaped pressure plate while punch and opposing punch descend in unison (fine blanking).[^R0152]

### Clearance and tool condition
- A clearance between 4% and 12% of sheet thickness is widely used; smaller clearance suits more ductile material but causes faster tool wear.[^R0327]
- For straight-line cuts on austenitic stainless steel, blade clearance is about 5% of material thickness, smaller than for carbon steel.[^R0138]
- Tight clearance produces a jagged edge near mid-thickness from secondary tearing, while excessive clearance produces a burr.[^R0327]
- Clearance that is too small gives an insufficient ragged fracture surface, while excessive clearance gives greater distortion and more energy required.[^R0144]
- Punch and die must be properly aligned with proper clearance to obtain good sheared edges.[^R0152]
- Burr formation is undesirable, must be removed afterward, and is reduced by proper die-punch clearance.[^R0493]
- Dull tools increase force and cause secondary fractures and rough edges.[^R0327]
- Blade gap must be verified against material thickness before cutting, and backgauges set for consistent cut dimensions across multiple workpieces.[^R0328]
- Practice cuts on scrap are needed; bending, ripping or tearing, or blades that cannot pass each other, indicate the blade gap must be adjusted.[^R0259]

### Blade angle and hold-down
- Mounting blades at a shear angle of about 15 degrees to the sheet length reduces shearing force, though a smaller shear angle improves sheared edge quality at the cost of higher force.[^R0403]
- Smaller rake/shear angles need more power but give less distortion; the smallest recommended angle is 1/2 degree. Larger angles such as 3.5 degrees reduce force but increase distortion and need higher hold-down pressure.[^R0138]
- Hold-down clamps the workpiece to prevent marking or denting during the cut.[^R0259]
- Secure workpiece clamping is required for shearing quality.[^R0328]

### Material limits
- Shearing is well suited to soft ductile metals such as aluminum, brass, bronze and mild steel.[^R0403]
- Shearing is not preferred for hard and brittle metals such as tungsten because it can fracture the part and wear the blade; it is also not ideal for lengths under 3.175 mm, and burrs may form.[^R0403]
- Harder, less ductile metal needs more shearing force.[^R0327]
- A shear rated for 6.35 mm carbon steel may be limited to 4.75 mm when shearing Type 304 stainless steel because of its higher forming force.[^R0138]
- Shears can give good accuracy for standard austenitic plate up to 25 mm thick; for HPASS the thickness rating must be reduced in proportion to their higher strength relative to Type 304.[^R0138]
- Straight-line shearing of austenitic stainless steel needs more powerful and rigid machines, tighter clearance and careful setup because of high ductility and work hardening.[^R0138]
- Titanium sheet up to about 3.56 mm thick is routinely sheared; a shear that cuts 4.8 mm low-carbon steel can cut 3.2 mm titanium.[^R0426]
- Shear cracks can occur on titanium sheets thicker than 2.0 mm; at least 0.25 mm must be removed from sheared edges, and blades must be sharp to prevent edge cracking.[^R0426]

### Force and noise reduction
- Stopping the punch midway through shearing and then accelerating it lowers noise, especially when stopped late in the shear, because pre-breakthrough load and horizontal vibration are reduced.[^R0482]
- Reversing shearing direction twice prevents burr formation, and burr-free shearing of aluminium alloy sheet was achieved with a servo press.[^R0482]
- A progressive stair die with punches of different lengths shears at multiple strokes, keeping maximum shearing force low.[^R0482]
- Servo control can reduce noise, burr and peak force.[^R0328][^R0482]

### Machines
- Power shearing machines and shearing presses are listed among metal forming machine tools.[^R0179]
- Straight edges are cut on squaring shears, and automated squaring shears use a CNC system to move and cut the material.[^R0139]
- Shear types include hydraulic shears, foot shears, scroll shears and throatless shears.[^R0139]
- In a shear machine, the upper moveable blade passes the fixed blade and the cut starts at the right side and moves left.[^R0259]

# Equations

$P_{max}=0.7\,\sigma_u\,h\,L$ gives the maximum shearing punch force, ignoring friction, where $P_{max}$ is the maximum punch force, $\sigma_u$ is the ultimate tensile strength, $h$ is the sheet thickness and $L$ is the total sheared edge length.[^R0144]

# Practical guidance
- Verify blade gap against material thickness before cutting, and set backgauges for consistent dimensions.[^R0328]
- Inspect cut edges for smoothness, burrs and distortion, and adjust blade clearance if necessary.[^R0328]
- Use practice cuts on scrap to check blade gap; bending, ripping or tearing indicates adjustment is needed.[^R0259]
- Keep blades sharp, since dull tools raise force and cause rough edges and secondary fractures.[^R0327][^R0426]
- Use hold-down clamps to prevent marking or denting, and increase clamp pressure for stainless steel straight-line cuts.[^R0259][^R0138]

# Related concepts

- [burr](/quality_defects/burr.md)
- [blanking](/tooling_equipment/blanking.md)
- [punching](/tooling_equipment/punching.md)
- [clearance](/tooling_equipment/clearance.md)
- [piercing](/tooling_equipment/piercing.md)
- [blade clearance](/tooling_equipment/shear-blade-clearance.md)
- [punch speed](/quality_defects/punch-speed.md)
- [rake angle](/tooling_equipment/rake-angle.md)
- [fine blanking](/tooling_equipment/fine-blanking.md)
- [press](/tooling_equipment/press.md)
- [shear blade gap](/tooling_equipment/shear-blade-gap.md)
- [blade bow](/tooling_equipment/blade-bow.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 42
[^R0139]: Chapter 17: Cold Forming Metal Sheet (Modern Metalworking) (), p. 3
[^R0144]: Sheet Metal Working (Metal Forming Unit 4.1) (), p. 23, 24
[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 3, 5, 7
[^R0179]: Description for 3542: Machine Tools, Metal Forming Types (), p. 1, 2
[^R0259]: Model T26472Z/G4011Z/T26751Z 3-in-1 Sheet Metal Machine Owner's Manual (2014), p. 25, 26
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 29, 30
[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 249, 250, 254
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 199, 200, 201
[^R0426]: Forming of Titanium and Titanium Alloys (2006), p. 4, 5
[^R0482]: Mechanical servo press technology for metal forming (2011), p. 13
[^R0493]: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I) (2009), p. 6, 7
