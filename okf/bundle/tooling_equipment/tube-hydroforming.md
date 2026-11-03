---
type: Process
title: tube hydroforming
description: Tube hydroforming expands a tube by internal fluid pressure, usually with axial feeding, to make lightweight, stiff, accurately dimensioned structural parts.
tags:
- tube hydroforming
- hydroforming
- internal pressure
- axial feeding
- automotive
- springback
sources:
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0422
  resource: /references/R0422.md
  title: Applications and capabilities of explosive forming
- id: R0488
  resource: /references/R0488.md
  title: 'Hydroforming highlights: sheet hydroforming and tube hydroforming'
- id: R0499
  resource: /references/R0499.md
  title: 'A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tube hydroforming is the forming of a tube blank by internal fluid pressure, usually combined with axial feeding by rams or cylinders that push material into the tube ends. Axial feeding replaces material that would otherwise thin during expansion. The process is used to make lightweight, stiff, accurately dimensioned structural parts for automotive and aerospace use. [^R0499][^R0412][^R0488]

# Key facts

### Advantages
- Produces high-value parts and weight reduction through more efficient section design. [^R0499]
- May be the only method able to form some one-piece geometries, because fluid acts from inside while new material is fed in. [^R0499]
- Offers part consolidation, weight reduction, improved strength and stiffness, accurate dimensions, less springback, lower tooling cost and fewer integrated processes. [^R0488][^R0412]
- Allows lightweight high-strength components, varying thickness or cross section, and replacing welded assemblies with one-piece parts. [^R0152]
- Allows bent tubes to be expanded to final shape, with strain hardening increasing rigidity and avoiding welds that add cost, weight and defects. [^R0499]
- An automotive engine cradle part count was reduced from 40 to 18 when changed from conventional to tube hydroforming. [^R0499]
- Widely used for mass production of low-weight, high-energy-absorbing automotive structural components, often preferred over stamping or welding. [^R0406]

### Disadvantages
- Long cycle time and relatively high tooling cost and setup. [^R0152]

### Process stages and control
- Key variables are the fluid pressure cycle, axial pressure or displacement, lubrication (friction), and temperature. [^R0499]
- Operation is either force-controlled (axial force varies with internal pressure) or stroke-controlled (axial stroke varies with internal pressure); axial force and stroke are strongly interrelated. [^R0406]
- A free forming stage occurs where the tube expands without tool contact, followed by a calibration stage where the tube takes the die shape under rising pressure, with no additional material fed from the axial cylinders. [^R0406]
- Combining internal pressure with axial force produces compressive axial stress, which delays thinning and tearing. [^R0412]
- If axial force is too large relative to pressure, material piles up at corners and wrinkles form; pressure and axial force must stay compatible. [^R0412]
- The main difficulty is controlling the internal pressure and axial force paths to avoid plastic flow localization, which leads to buckling or fracture. [^R0406]

### Pressures and tooling
- Welded tube blanks are commonly used to reduce cost, and the weld line can withstand internal pressures up to about 300 MPa. [^R0488]
- Normal internal pressure in industrial tube hydroforming is about 400 MPa, sometimes 600 MPa, and exceptionally about 1000 MPa. [^R0488]
- Tooling is classified as two-axis, three-axis or multi-axis depending on the influence of the side punches. [^R0488]

### Related process
- Explosive tube forming can form and punch a 316 stainless steel tube of 130 mm inner diameter, 1 mm wall and 2.3 m length in one operation, reducing the need for joins in corrosive environments. [^R0422]

# Equations
- Koç's estimate of final calibration pressure: $P_k = 1.2\,\sigma\,\frac{t_0}{r_c}$, where $P_k$ is the calibration pressure, $\sigma$ is the tensile strength, $t_0$ is the wall thickness and $r_c$ is the smallest corner radius. [^R0499]

# Practical guidance
- Keep internal pressure and axial force compatible so that material does not pile up at corners or wrinkle, and do not let the axial feed be so large relative to pressure that wrinkles form. [^R0412]
- Control the internal pressure and axial force paths to avoid plastic flow localization, buckling or fracture. [^R0406]

# Related concepts

- [axial feeding](/formability_failure/axial-feeding.md)
- [hydroforming](/tooling_equipment/hydroforming.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [sheet hydroforming](/plasticity/sheet-hydroforming.md)
- [loading path](/process_design_simulation/loading-path.md)
- [buckling](/formability_failure/buckling.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [formability](/formability_failure/formability.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [explosive forming](/process_design_simulation/explosive-forming.md)
- [internal high pressure forming](/tooling_equipment/internal-high-pressure-forming.md)
- [springback](/springback_residual/springback.md)

[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 40
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 15, 16
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 262, 263
[^R0422]: Applications and capabilities of explosive forming (2002), p. 13
[^R0488]: Hydroforming highlights: sheet hydroforming and tube hydroforming (2004), p. 2
[^R0499]: A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing (2020), p. 2, 3, 5, 6, 7, 14, 34
