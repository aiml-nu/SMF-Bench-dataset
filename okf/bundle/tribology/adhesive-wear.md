---
type: Defect
title: adhesive wear
description: Wear mechanism in which material is detached and transferred between sliding surfaces through adhesive junctions at asperity contacts, dominant in dry forming and hot stamping.
tags:
- wear
- adhesion
- galling
- tribology
- sheet metal forming
- asperity
aliases:
- adhesion wear
sources:
- id: R0022
  resource: /references/R0022.md
  title: Friction and Wear Interdisciplinary Workshop
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0436
  resource: /references/R0436.md
  title: 'Hot stamping of boron steel sheets with tailored properties: A review'
- id: R0454
  resource: /references/R0454.md
  title: Tooling and Die Wear (AHSS Application Guidelines)
- id: R0465
  resource: /references/R0465.md
  title: 'Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets'
- id: R0472
  resource: /references/R0472.md
  title: Friction and wear mechanisms during hot stamping of AlSi coated press hardening steel
- id: R0474
  resource: /references/R0474.md
  title: Galling phenomena in metal forming
- id: R0477
  resource: /references/R0477.md
  title: Effects of temperature on friction and degradation of dry film lubricants during sliding against aluminum alloy sheets
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Adhesive wear is material loss caused by adhesive bonding at asperity junctions between sliding surfaces. Junctions form and then fail in shear or tension, transferring or detaching material, with the softer metal usually forming the wear particles [^R0023][^R0490]. In sheet metal forming it is the dominant mechanism in several processes and is the first stage of galling [^R0465][^R0474].

# Key facts

### Mechanism
- Asperities form adhesive junctions that fail under tensile or shear stress, detaching material [^R0023][^R0490].
- Junction shearing during sliding is the origin of adhesive wear; the softer metal usually forms wear particles that loosen over repeated cycling [^R0490].
- Friction and heat cause micro-welding between asperities; failure of these welds tears fragments from the weaker surface [^R0454].
- Debris formed by asperity interlocking and fracture is the basis of Archard's approach to this wear [^R0024].
- Solid-to-solid contact is not strictly necessary: force transmitted through a fluid film with a directional component can fracture and detach particles, from ambient pressures of 1e-5 torr to full hydrodynamic lubrication [^R0022].
- Mild adhesive wear is the limit case in which wear particles do not act as abrasives; more severe conditions lead to catastrophic wear [^R0022].
- Mild adhesive wear is the regime in which Archard-type relations apply [^R0022][^R0024].

### Conditions and influences
- Stronger adhesive forces give greater wear, particularly under dry contact [^R0023].
- The most severe adhesive wear occurs between clean surfaces under high normal load and in vacuum; surface oxide films significantly reduce it [^R0490].
- Adhesive wear can smooth surfaces and reduce friction [^R0023].
- Lubricants are important in preventing adhesive wear; aluminium pick-up on a steel pin grew at elevated sheet temperature [^R0477].
- Adhesive layer build-up on hot stamping tools increases significantly for short austenitization durations [^R0436].
- Zn and AlSi-coated blanks in hot stamping tend to cause mainly adhesive wear on tool surfaces [^R0436].
- Adhesive galling proceeds more slowly than compaction galling when the surface topography does not trap debris [^R0472].

### Forming applications
- Cold forming of aluminium sheet at room temperature: adhesive wear is the most common wear mechanism [^R0477]. Aluminium transfers to the steel tool, increasing friction and possibly causing galling [^R0477].
- Dry micro forming: adhesion of workpiece material to the tool causes scratches, chipping and tool wear; an ion-irradiated tool gave scratches and chipping, while an air-blasted tool gave smoother cup surfaces [^R0406].
- Coated tools such as WC-C reduced sticking of aluminium foil in pin-on-disk tests [^R0406].
- Dry SOFS tests: adhesive wear of the sheet controls throughout galling, and abrasive scratching follows from transferred material building up on the tool [^R0465]. Local adhesive wear and lump formation begin in the first sliding regime, creating local sheet-to-sheet contact [^R0465].
- Hot forging: wear probably starts with adhesion, and adhesion patches grow by adding material transferred in previous cycles [^R0474].
- Adhesion wear grows through detachment of agglomerates and scratching cycles until it appears as galling; the total sliding distance is relatively long [^R0474].
- Hot strip drawing: adhesive and abrasive wear are both observed and control material losses [^R0472].
- Mixed wear, a combination of adhesive and abrasive wear, is described as a combination in which fragments are torn from the weaker surface [^R0454].

### Related severe forms
- Shearing of adhesive junctions is severe in galling, scuffing or seizure [^R0490].

# Practical guidance
- Use coated tools such as WC-C to reduce sticking in dry micro forming [^R0406].
- Use lubricants to prevent adhesive wear in aluminium forming, especially at elevated sheet temperature [^R0477].
- Avoid short austenitization durations in hot stamping, since they increase adhesive layer build-up on tools [^R0436].
- Keep surface oxide films in place, since they significantly reduce adhesive wear [^R0490].

# Related concepts

- [abrasive wear](/tribology/abrasive-wear.md)
- [galling](/tribology/galling.md)
- [tool coating](/tooling_equipment/tool-coating.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [archard wear equation](/tribology/archard-wear-equation.md)
- [fretting](/tribology/fretting.md)
- [wear classification](/tribology/wear-classification.md)
- [archard wear model](/tribology/archard-wear-model.md)
- [third body](/tribology/third-body.md)
- [critical length scale for wear debris](/tribology/critical-length-scale-for-wear-debris.md)
- [archard wear law](/tribology/archard-wear-law.md)
- [surface roughness](/quality_defects/surface-roughness.md)

[^R0022]: Friction and Wear Interdisciplinary Workshop (1968), p. 14, 17
[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 5, 26
[^R0024]: A variational method to wear with embedded roughness (2025), p. 1, 3, 4
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 124, 135
[^R0436]: Hot stamping of boron steel sheets with tailored properties: A review (2016), p. 8, 9
[^R0454]: Tooling and Die Wear (AHSS Application Guidelines) (), p. 6
[^R0465]: Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets (2009), p. 6, 8
[^R0472]: Friction and wear mechanisms during hot stamping of AlSi coated press hardening steel (2017), p. 2, 7, 8
[^R0474]: Galling phenomena in metal forming (2021), p. 5, 13, 14
[^R0477]: Effects of temperature on friction and degradation of dry film lubricants during sliding against aluminum alloy sheets (2023), p. 1, 11
[^R0490]: Roll Forming Handbook (2005), p. 192
