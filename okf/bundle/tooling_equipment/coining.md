---
type: Operation
title: coining
description: Coining is a high-pressure, through-thickness compression operation that imprints fine detail, thins small areas, or finishes bead edges, trading very low springback and tight tolerances against high force and tool wear.
tags:
- coining
- springback
- bending
- embossing
- tool wear
- stamping
sources:
- id: R0177
  resource: /references/R0177.md
  title: 'Bead rolling: Tips and Tricks'
- id: R0180
  resource: /references/R0180.md
  title: 'Design Tips for Sheet Metal Bending: Best Techniques and Practices'
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0308
  resource: /references/R0308.md
  title: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0428
  resource: /references/R0428.md
  title: High-Velocity Metal Forming
- id: R0482
  resource: /references/R0482.md
  title: Mechanical servo press technology for metal forming
- id: R0484
  resource: /references/R0484.md
  title: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
- id: R0573
  resource: /references/R0573.md
  title: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Coining is a local forging-type operation in which the sheet is heavily compressed through its thickness by closed dies or an impression tool to imprint fine features, thin a small area, or form grooves. It needs very high pressure because the workpiece is thin. It is used where very low springback and tight tolerances are required, though it restricts metal movement and can damage the surface.[^R0573][^R0412][^R0482][^R0327]

# Key facts

### Forming behaviour
- Coining is a local forging operation where through-thickness compression is the principal deformation.[^R0573]
- It compresses the sheet heavily in the through-thickness direction to produce intricate shapes on sheets of about 1 to 2.5 mm thickness.[^R0412]
- Compression of thin plate between closed shallow-cavity dies at room temperature requires very high pressure.[^R0482]
- Coining compresses the material, causing slight thinning.[^R0180]
- The material at the bend thins and can work-harden or be damaged if overdone.[^R0213]
- Coining restricts metal movement, causes localized strain and surface damage, so it is often omitted in stamping.[^R0327]

### Springback and accuracy
- Coining achieves very high angle accuracy of about ±0.2° with minimal springback (about 0%).[^R0180]
- Coining gives practically zero springback and very tight tolerances.[^R0213]
- Coining gives improved thickness tolerance and surface quality and is used to minimize springback after part removal.[^R0327]

### Force and tooling
- Coining force is often 5 to 10 times higher than air bending force.[^R0213]
- In the studied washer, coining is the operation requiring the highest load and drives most of the maximum force.[^R0484]
- Coining of 1 m square aluminum sheet at a static pressure of about 300 MPa would need a press force of about 300 MN.[^R0428]
- Accelerating a 1 mm aluminum sheet to 50 m/s into a steel die can produce coining pressures; the unrestrained 5 cm steel die would recoil at only about 0.34 m/s.[^R0428]
- Coining has high tool wear and is suited to materials below about 6 mm thick.[^R0180]
- Teeth of the coining die bear very high compressive and shear stress and may wear or break, making it the most maintained tool.[^R0484]
- In roll forming, coining is not typical and requires more force to thin material than to form it.[^R0491]

### Process examples
- Repeated hammering at fixed slide position on a servo press completed shallow grooves on a thrust bearing; at 392 kN the grooves were fully formed, while lower pressure left them incomplete.[^R0482]
- Coining is used to produce a groove in a beverage can lid or to thin a small area of sheet.[^R0573]
- Coining finishes a bead by hammering a corking tool with a hole matching the bead line spacing, which creates a smooth radius connecting the two sharp edge lines so the bead fades into the panel.[^R0177][^R0177]
- Corking tools can be made from round stock with a bore equal to the bead line spacing; aluminum tools suit aluminum panels, while steel panels need a hardened steel tool.[^R0177]
- Coining of a blanked valve edge on a mechanical eccentric press introduced compressive residual stress over almost the whole chamfer, with only a very small tensile zone (sigma1 about +1100 MPa) on the chamfer surface in UHB 20C.[^R0308][^R0308]
- Coining increased fatigue cycles to fracture from about 50,200 (blanked) to about 158,200 cycles.[^R0308]
- Coining can be used to impart compressive residual stress into a blanked edge to improve fatigue endurance.[^R0308]
- Coining is a high-pressure embossing of fine surface detail; high-velocity impact can reach coining-like pressures over large areas with light equipment.[^R0428]

# Practical guidance
- Use a shaft, bearing and drive set that can carry the coining load, since proper shaft diameters, bearings and drives must be available.[^R0491]
- Keep the coining die well maintained, because its teeth wear or break under very high stress.[^R0484]
- Apply enough pressure to fully form the feature; lower pressure leaves grooves incomplete.[^R0482]
- Use a tool material matched to the panel, with aluminum corking tools for aluminum and hardened steel tools for steel.[^R0177]
- Avoid overdoing the coining, since it can work-harden or damage the material.[^R0213]

# Related concepts

- [springback](/springback_residual/springback.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [tool wear](/tooling_equipment/tool-wear.md)
- [bottom bending](/plasticity/bottoming.md)
- [ironing](/plasticity/wall-ironing.md)
- [bead rolling](/tooling_equipment/bead-rolling.md)
- [residual stress](/springback_residual/residual-stress.md)
- [chamfer](/quality_defects/chamfer.md)
- [fatigue life](/formability_failure/fatigue-life.md)
- [blanking](/tooling_equipment/blanking.md)
- [embossing](/formability_failure/embossing.md)
- [impact pressure](/process_design_simulation/impact-pressure.md)

[^R0177]: Bead rolling: Tips and Tricks (), p. 4, 5
[^R0180]: Design Tips for Sheet Metal Bending: Best Techniques and Practices (), p. 4, 5
[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 7, 8
[^R0308]: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method (2006), p. 5, 7, 9
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 28
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 11
[^R0428]: High-Velocity Metal Forming (2006), p. 5
[^R0482]: Mechanical servo press technology for metal forming (2011), p. 14
[^R0484]: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping (2023), p. 9, 13
[^R0491]: Roll Forming Handbook (2005), p. 76
[^R0573]: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 7
