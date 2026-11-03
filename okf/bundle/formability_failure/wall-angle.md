---
type: Property
title: wall angle
description: Wall angle is the steepness of a formed sheet wall relative to the horizontal or the initial sheet, controlling thinning, formability, force and fracture risk.
tags:
- wall angle
- incremental forming
- formability
- thinning
- draft angle
- SPIF
sources:
- id: R0142
  resource: /references/R0142.md
  title: Digital Sheet Metal Forming (Figur overview slides)
- id: R0265
  resource: /references/R0265.md
  title: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming
- id: R0269
  resource: /references/R0269.md
  title: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Wall angle describes how steep a formed wall is, measured between the undeformed blank and the deformed wall, or equivalently relative to the horizontal or to the normal of the initial clamping plane. It is a geometry-intrinsic parameter that governs local forming behaviour. Wall angle is a key driver of thickness distribution, force, formability and fracture in sheet forming processes.

# Key facts

### Formability and fracture
- Formability decreases as wall angle increases, so studies have sought the maximum wall angle that can be formed [^R0405]
- Fracture can occur in single-stage incremental forming even at wall angles below 90 degrees, so the wall angle must be tuned to avoid fracture [^R0405]
- Vertical (90 degree) walls are difficult to form in single-stage forming and lead to failure; they can be produced by multistage forming [^R0405][^R0405]
- Multistage incremental forming with varying wall angles can increase formability and lower crack development [^R0405]
- Sandwich panels formed by SPIF reached a 45 degree wall angle without failure for a steel-polypropylene-steel core, while an aluminium-core panel fractured at 40 degrees [^R0497]

### Thinning and thickness distribution
- Non-uniform thickness distribution is more frequent at higher wall angles; a multi-pass approach with gradually increasing wall angle gives uniform thickness [^R0405]
- Thinning increases with wall angle; for a circular generatrix a larger wall angle gives less thickness reduction than a straight generatrix [^R0405]

### Force, energy and deformation mechanics
- A larger wall angle requires more deformation energy [^R0405]
- Increasing step-down size or decreasing the wall angle was reported to reduce deformation energy in SPIF [^R0497]
- A smaller wall angle increases bending time and strain hardening, which helps offset thinning and reduces peak force [^R0405][^R0405]
- A larger wall angle causes more bending in a short time, increasing peak force and reducing strain hardening, so fracture occurs earlier [^R0405]

### Tooling and machine setup
- The wall or draw angle beta defines the angle between the un-deformed and deformed part of the sheet [^R0269]
- The maximum shifting angle of the supporting tool is limited by the actual draw angle so that the force acts normal to the surface [^R0269]
- When the part contains more than one wall angle, the eccentricity of the upper tool must be adjusted to each [^R0269]
- Specimens were extruded to wall angles between 30 and 60 degrees; smaller draft angles exceed process limits and larger ones make surfaces intersect [^R0265]

### Reported best practice values
- The best practice wall angle for the Figur G15 is 60 degrees, equivalent to 30 degrees of draft; steeper walls require tools still in development [^R0142]

# Equations
- $\beta$: wall (draw) angle between the undeformed and deformed sheet, as defined in the source notes [^R0269]
- Draft angle equivalence: $\text{draft} = 90^\circ - \text{wall angle}$, so a 60 degree wall angle corresponds to 30 degree draft [^R0142]

# Practical guidance
- Keep the wall angle below the level causing fracture for the chosen process; the notes indicate tuning is required even below 90 degrees [^R0405]
- For near-vertical walls, use multistage forming with gradually increasing wall angle to improve formability and thickness uniformity [^R0405][^R0405]
- Use 60 degree wall angle (30 degree draft) as the best practice for the Figur G15 [^R0142]
- Adjust upper tool eccentricity for each wall angle when a part has several [^R0269]

# Related concepts

- [formability](/formability_failure/formability.md)
- [forming force](/process_design_simulation/forming-force.md)
- [fracture](/formability_failure/fracture.md)
- [draw depth](/formability_failure/draw-depth.md)
- [digital sheet forming](/process_design_simulation/digital-sheet-forming.md)
- [support angle](/process_design_simulation/support-angle.md)
- [geometric deviation](/quality_defects/geometric-deviation.md)
- [sine law thinning estimate](/formability_failure/sine-law-thinning-estimate.md)
- [eccentric tool mounting](/tooling_equipment/eccentric-tool-mounting.md)
- [sine law](/plasticity/sine-law.md)
- [thickness distribution](/quality_defects/thickness-distribution.md)
- [sine law of thickness](/formability_failure/sine-law-of-thickness.md)

[^R0142]: Digital Sheet Metal Forming (Figur overview slides) (2022), p. 8
[^R0265]: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming (2019), p. 2, 3, 4
[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 4, 7, 14
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 22, 23, 51, 56, 63, 69, 71, 134, 137, 139, 259
[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 23, 27
