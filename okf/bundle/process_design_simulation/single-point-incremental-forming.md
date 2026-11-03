---
type: Process
title: single point incremental forming
description: Single point incremental forming (SPIF) progressively shapes a clamped flat sheet into a 3D part using one tool moving along a toolpath, with no dedicated die.
tags:
- incremental forming
- spif
- dieless forming
- sheet metal
- cnc
- small batch
aliases:
- single-point incremental forming
- single-point incremental sheet forming
sources:
- id: R0267
  resource: /references/R0267.md
  title: Robot-based incremental sheet forming - the tool path planning
- id: R0269
  resource: /references/R0269.md
  title: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach
- id: R0272
  resource: /references/R0272.md
  title: Tool path planning for hole-flanging process using single point incremental forming
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0445
  resource: /references/R0445.md
  title: Revisiting the fundamentals of single point incremental forming by means of membrane analysis
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
- id: R0494
  resource: /references/R0494.md
  title: 'The technology of Incremental Sheet Forming: A brief review of the history'
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
- id: R0536
  resource: /references/R0536.md
  title: 'A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes'
- id: R0537
  resource: /references/R0537.md
  title: Exergy analysis of incremental sheet forming
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Single point incremental forming (SPIF) is a dieless sheet forming process in which a flat sheet, clamped at its edges or periphery, is progressively deformed into a three-dimensional shape by a single tool, usually hemispherical, moving along a predefined toolpath [^R0405][^R0447][^R0550]. The back surface of the sheet is unsupported, or supported only by a backing plate [^R0447][^R0492]. The process is run on a CNC milling machine or machining centre using CAD/CAM toolpath generation [^R0405][^R0445].

# Key facts

### Tooling and process setup
- Only one point of the sheet contacts the tool; the lower surface stays contact-free and deformation is vertically inward, which is why the process is called negative ISF [^R0405].
- SPIF uses single-point contact of a CNC milling tool, whereas two-point incremental forming contacts both sides [^R0405].
- No dedicated die or punch is needed, so costly tooling is avoided [^R0405][^R0447][^R0497].
- Typical tool diameter is between 5 and 20 mm with a hemispherical tip [^R0267].
- The sheet and fixing system are fixed while the punch moves in combined vertical and horizontal motions; the most used toolpaths are contour curves and spatial spirals [^R0267].
- The perimeter stays fixed while the punch moves the blank centre downward along contours drawn from the outside inwards [^R0269][^R0494].
- A backing plate is still needed to create a clear change of angle at the sheet surface [^R0492].

### Advantages
- Low forming force, high formability and design flexibility, with short lead time suited to low-volume production [^R0405].
- Forming forces are low because deformation is localised around the tool, keeping strength requirements of the positioning system modest [^R0447].
- Forces do not increase with part size, so part size is limited mainly by machine size [^R0492].
- Parts can be formed directly from CAD data, design changes are easily accommodated, and metal rapid prototypes can be made [^R0492].
- Low investment cost and high flexibility [^R0405][^R0536].
- Achieves much higher formability than stamping in terms of the forming limit curve, though the mechanism is debated between necking-stabilised and fracture-without-necking views [^R0447].
- Economic breakeven against die-based processes is roughly a few hundred parts [^R0447]; another study gives 100-1000 parts depending on the mass production process [^R0447].

### Limitations
- Undesired bending and large springback; back clamping and modified toolpaths reduce these but reduce flexibility [^R0405].
- Poor dimensional accuracy, uneven thickness distribution and inability to form negative curvature [^R0405].
- Biaxial deformation makes precise corners and edges harder to produce [^R0405].
- Forming time is much longer than deep drawing or stamping; cycle time is much longer than stamping [^R0492][^R0536][^R0497].
- Right angles cannot be formed in one step and need several steps [^R0492].
- Tool path length grows rapidly with part size, making the process time consuming [^R0447].
- Excessive thinning is one of the main drawbacks [^R0550].
- Early constraints were accuracy and productivity; sub-millimetre tolerances are achievable for convex shapes with toolpath optimisation but not yet robustly for complex shapes [^R0447].
- High-speed variants are limited by tool position accuracy under dynamic loads [^R0447].
- Mass manufacture needs higher feed rates to be competitive, which changes machine design requirements [^R0497].

### Geometry limits
- Parts with a wall angle up to about 65 degrees can be produced in one pass; frustums of a pyramid fracture above about 65 degrees and cones above about 70 degrees [^R0405].
- A vertical sidewall should be avoided to prevent fracture; a conical sidewall is generally used, and a small wall inclination produces much more material waste [^R0550].
- Steep wall angles cannot be formed in a single pass [^R0497].

### Process parameters
- Four major formability parameters: sheet thickness, step down size, tool speed and tool radius [^R0445].
- Smaller forming tools concentrate strain in the deformation zone and give better formability; larger tools spread strain and make the process resemble stamping [^R0445].
- Step size is the vertical distance between successive contours; smaller steps increase forming time because more z-plane motions are needed [^R0405][^R0267].
- Formability decreases as step size increases, according to Kim and Park (2002) [^R0405].
- Toolpath parameters such as tool pitch, wall inclination and positioning of the shape relative to the blank strongly affect minimum thickness and accuracy [^R0550].
- Minimum quantity lubrication with constant tool step down and feed rate improved surface quality and dimensional accuracy by 14.60% [^R0405].
- Counter-rotation of the tool at 30 rpm was used to reduce friction in a Ti6Al4V study [^R0550].

### Material and temperature observations
- In SPIF of DP590 steel, fractured regions showed average grain size of about 0.72 to 0.76 micrometres, roughly half the undeformed grain size of 1.56 micrometres [^R0405].
- Titanium Ti6Al4V has poor room-temperature formability and is often heated in heat-assisted SPIF (HA-SPIF), often using laser heating [^R0550]. HA-SPIF improves formability but the resulting surface finish is generally low quality [^R0550].
- In a Ti6Al4V study, 0.8 mm parts were formed with WC or steel spherical tools of 10 or 12 mm diameter at 25 to 400 °C, using a helical path with 0.5 mm pitch per revolution and feed rate 600 mm/min without lubrication [^R0550].
- Hot SPIF of Ti-6Al-4V has been studied with heating units, temperature cycles and cost assessment [^R0405].

### Thickness and surface
- In a cranial prosthesis study with a 1 mm sheet, minimum thickness of about 0.9 mm occurred at the outer edge [^R0550].
- Thickness prediction for multi-stage SPIF is a major challenge; analytical and geometric models exist for cones and hemispheres [^R0447].
- One surface shows small linear grooves from tool tip contact, the other shows orange-peel roughness from large surface strains [^R0358].
- An oblique roller-ball tool was developed to avoid surface scratching by clamping the ball at an angle [^R0473].

### Energy and forces
- In the tested SPIF cases with 45 degree wall angle, forces reached a steady state after a transient phase, with peaks repeating at each loop because the punch steps down 1 mm per loop [^R0536].
- SPIF deformation energy was always significantly higher than stamping energy for the same part, because total displacement is much larger even though forces are lower [^R0536].
- Single sided incremental forming on the tested machine used about 480 W idle power, 80 W for tool tip positioning and 0 to 50 W for forming; process efficiency for aluminium was about 1% [^R0537].

### Literature notes
- SPIF originated from conventional spinning and was initially used for axisymmetric parts [^R0358].
- For axisymmetric geometries, forming parts within seconds has been demonstrated experimentally [^R0447].
- Friction is hard to separate from plastic deformation resistance, so few experiments model its conditions [^R0473].
- SPIF has many open publications but no general patents were found in one review [^R0494].

# Equations
No equations were given in the source notes.

# Practical guidance
- Avoid vertical sidewalls; use a conical sidewall [^R0550].
- In the cranial prosthesis study, a 30 degree sidewall inclination, 6 mm hemispherical tool, 0.05 mm step depth and feed rate 2 m/min were used with the blank heated to 420 C [^R0550].
- Use smaller forming tools to improve formability [^R0445].
- Use back clamping or modified toolpaths to reduce bending and springback, accepting reduced flexibility [^R0405].
- Use a backing plate when a clear angle change is needed [^R0492].

# Related concepts

- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [springback](/springback_residual/springback.md)
- [two point incremental forming](/process_design_simulation/two-point-incremental-forming.md)
- [tool diameter](/tooling_equipment/tool-diameter.md)
- [tool path](/process_design_simulation/tool-path.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [backing plate](/tooling_equipment/backing-plate.md)
- [two-sided incremental sheet forming](/process_design_simulation/two-sided-incremental-sheet-forming.md)
- [hole flanging](/formability_failure/hole-flanging.md)
- [necking](/formability_failure/necking.md)
- [orange peel](/quality_defects/orange-peel.md)

[^R0267]: Robot-based incremental sheet forming - the tool path planning (2021), p. 1, 3
[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 1, 2
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 11
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 24, 28, 38, 112, 125, 126, 129, 130, 136, 139, 147, 263, 266, 278, 283
[^R0445]: Revisiting the fundamentals of single point incremental forming by means of membrane analysis (2008), p. 1
[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 1, 2, 5, 6, 15, 18, 19, 21, 25
[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 25, 28
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 3, 4
[^R0494]: The technology of Incremental Sheet Forming: A brief review of the history (2010), p. 6
[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 2, 3
[^R0536]: A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes (2012), p. 3, 4, 7, 8, 13, 14
[^R0537]: Exergy analysis of incremental sheet forming (2012), p. 3
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 6, 7, 10, 11, 14, 69, 79, 82
