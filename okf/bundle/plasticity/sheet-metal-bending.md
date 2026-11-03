---
type: Process
title: sheet metal bending
description: Sheet metal bending is a cold-forming process that plastically deforms flat sheet about a straight axis into angles, V, U or channel shapes, or curves, without cutting or changing sheet volume.
tags:
- sheet metal
- bending
- press brake
- cold forming
- yield strength
- bend radius
aliases:
- metal bending
sources:
- id: R0173
  resource: /references/R0173.md
  title: An Engineers' Guide to Sheet Metal Bending
- id: R0180
  resource: /references/R0180.md
  title: 'Design Tips for Sheet Metal Bending: Best Techniques and Practices'
- id: R0199
  resource: /references/R0199.md
  title: 'How to Bend Sheet Metal: The Basics'
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0222
  resource: /references/R0222.md
  title: Safety Tips for Fabricating Sheet Metal
- id: R0225
  resource: /references/R0225.md
  title: 'Sheet Metal Bending: Definition, Purpose, How It Works, Advantages, and Examples'
- id: R0228
  resource: /references/R0228.md
  title: 'Sheet Metal Forming: Process & Application'
- id: R0271
  resource: /references/R0271.md
  title: Error compensation and path planning for sheet metal bending process based on improved modeling algorithms
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0574
  resource: /references/R0574.md
  title: Preface to the first edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet metal bending is a fabrication process that forms angular or curved shapes in sheet metal by applying force that exceeds the material's yield strength, so the sheet deforms plastically about a straight axis. It is performed with press brakes, rollers or CNC machines, typically by pressing the workpiece over a die with a punch, and the sheet volume is unchanged. It produces parts without cutting, welding or riveting[^R0213][^R0225][^R0173][^R0180][^R0271].

# Key facts

### Process and scope
- Bending deforms metal into an angle or shape without cutting it, usually by pressing a workpiece on a die with a punch[^R0213].
- Standard sheet metal bending is a cold-forming process; hot bending or localized heating is used only for very thick or hard materials[^R0213].
- The most common method is a press brake[^R0225][^R0228].
- Bending is one of the most commonly used processes for forming sheet metal parts[^R0180].
- Bending is described as the simplest and most common way to shape sheet metal, done by laying the metal over a form such as a table edge or by hammering it into shape[^R0222].
- Alternative methods include air bending, V-bending, bottom bending, edge bending and roll bending[^R0403][^R0173].
- Deformation in both large and small radius bends is studied in the literature[^R0574].

### Stresses and material behaviour
- The material must exceed its yield strength to bend permanently, so bending induces both tensile and compressive stresses in the metal[^R0213].
- Bending deforms the sheet plastically while its volume is unchanged[^R0180].
- Thicker material springs back less after bending[^R0228].
- Bending parallel to the rolling direction can produce cracks along the outside of the bend, while bending across the rolling direction avoids them[^R0485].
- Elongated inclusions (stringers) aligned with the rolling direction reduce the bend ductility of the sheet[^R0485].

### Limits and suitability
- Bending is usually limited to a maximum sheet thickness of about 6 mm[^R0228].
- Bending is best suited to lower production volumes and very thin metal for which casting is not effective[^R0225].
- Bending is most economical for lot sizes of several hundred to several thousand units[^R0173].
- Bending is a much faster, cheaper and more efficient way of producing thin-walled parts than machining them[^R0225].
- Bending can create complete parts from a single sheet, often faster and cheaper than welding or riveting[^R0173].

### Tooling and accuracy
- Bending needs little or no dedicated tooling because common punches and dies can produce most standard bends, which shortens lead times[^R0173].
- Parts from bending can be accurate to about ±0.05 mm in some cases, and this accuracy repeats across a production run with CNC machines[^R0173].
- Bending can add stiffness to a sheet metal part and create lips, joggles, flanges and indents[^R0225].

### Automotive and robotic applications
- Large sheet metal shaping in automotive repair is typically applied to fenders, door panels and hoods damaged in an accident, rusted, or eroded through use[^R0199].
- Small dents and dings are often repaired by hand shaping small pieces of sheet metal rather than working with large panels[^R0199].
- Bending is widely used in transportation and aerospace[^R0271].
- Integrating intelligent robots with bending machines gives more accurate and diversified bending, replaces manual labor in high-risk environments, and improves production efficiency[^R0271].

### Typical workflow
- Typical bending steps are flat pattern design with bend allowances or deductions, flat blank cutting, machine and tool setup, the bending operation against back gauges, and finishing and quality checks[^R0213].
- The starting blank should be oversized compared with the total straight-line length of the finished part, because the bend region lengthens the material[^R0403].

# Practical guidance
- Ideal die clearance for bending is typically 8-12% of material thickness[^R0228].
- Recommended minimum bend radius is 1x thickness for mild steel and 1.5x thickness for stainless steel; a smaller radius can crack the part[^R0228].

# Related concepts

- [springback](/springback_residual/springback.md)
- [bend radius](/springback_residual/bend-radius.md)
- [bend allowance](/springback_residual/bend-allowance.md)
- [press brake](/tooling_equipment/press-brake.md)
- [rolling](/process_design_simulation/rolling.md)
- [brake press bending](/tooling_equipment/brake-press-bending.md)
- [stamping](/tooling_equipment/stamping.md)
- [k-factor](/springback_residual/k-factor.md)
- [sheet metal shaping](/process_design_simulation/sheet-metal-shaping.md)
- [die clearance](/tooling_equipment/punch-die-clearance.md)
- [minimum bend radius](/formability_failure/minimum-bend-radius.md)
- [cracking](/quality_defects/cracking.md)

[^R0173]: An Engineers' Guide to Sheet Metal Bending (), p. 1, 2, 8, 9
[^R0180]: Design Tips for Sheet Metal Bending: Best Techniques and Practices (), p. 3
[^R0199]: How to Bend Sheet Metal: The Basics (), p. 1, 2
[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 1, 2, 3
[^R0222]: Safety Tips for Fabricating Sheet Metal (), p. 2
[^R0225]: Sheet Metal Bending: Definition, Purpose, How It Works, Advantages, and Examples (2023), p. 2, 3
[^R0228]: Sheet Metal Forming: Process & Application (), p. 3, 9, 10
[^R0271]: Error compensation and path planning for sheet metal bending process based on improved modeling algorithms (2024), p. 1
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 242
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 24
[^R0574]: Preface to the first edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1
