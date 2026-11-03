---
type: Material
title: lubricant
description: Lubricants are fluid films, oils or coatings applied to sheet metal and tooling to reduce friction, galling and heat in forming, with selection becoming more demanding as steel strength rises.
tags:
- lubricant
- friction
- galling
- forming
- heavy-duty
- aluminum
sources:
- id: R0140
  resource: /references/R0140.md
  title: Analysis of the risk of galling in sheet metal stamping dies with drawbeads
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0415
  resource: /references/R0415.md
  title: Forming of Nickel and Cobalt Sheet Alloys
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0462
  resource: /references/R0462.md
  title: Investigation of galling in forming galvanized advanced high strength steels (AHSSs) using the twist compression test (TCT)
- id: R0465
  resource: /references/R0465.md
  title: 'Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets'
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
- id: R0476
  resource: /references/R0476.md
  title: Lubrication (AHSS Application Guidelines)
- id: R0537
  resource: /references/R0537.md
  title: Exergy analysis of incremental sheet forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A lubricant in sheet metal forming is an oil, fluid film, coating or dry-applied layer that reduces friction between sheet and tooling. Its film stability governs whether galling occurs, and its failure is linked to frictional heating. Lubricant demands rise with sheet strength because higher strength produces higher forces, contact pressures and temperatures [^R0476][^R0465][^R0140].

# Key facts

### Functions and selection
- Lubricants control metal flow from the binder, redistribute strain over the punch, reduce galling and scoring, remove heat from the deformation zone, prevent corrosion before finishing and remain removable after storage [^R0476].
- Lubricant selection is a key galling control; lubricant choice had a major effect on galling in model wear tests [^R0465][^R0462].
- Application method, distribution and cleaning method all influence forming and subsequent operations [^R0476].
- Lubricity varies widely between types [^R0415].

### Heavy-duty and elevated temperature use
- Heavy-duty lubricants are required for most cold forming of nickel and cobalt alloys [^R0415].
- Warm and hot forming usually needs heavy-duty lubricants with fillers; many industries have replaced graphite black lubricants with white polymer, carvone or liquid glass based lubricants [^R0358].
- Lubricants for nickel and cobalt alloys must be heavy duty and easily removable [^R0415].
- Sulfur and zinc embrittle nickel alloys at annealing or aging temperatures, and chlorine can pit them after long exposure [^R0415].
- Work formed in zinc alloy dies should be flash-pickled in nitric acid before heat treatment to prevent zinc embrittlement [^R0415].
- Molybdenum disulfide is seldom recommended for nickel alloys because it is difficult to remove [^R0415].

### Lubricant types by severity
- Mild forming with less than 10% reduction can use unpigmented mineral oils; polar lubricants such as lard oil and castor oil are preferred for mild forming [^R0415].
- Metallic soap, wax or extreme-pressure lubricants are used for more severe forming [^R0415].
- Mill oil, used to prevent rusting of stored steel, was a relatively poor lubricant, whereas a proprietary soap-base lubricant was the best of those tested [^R0455].
- Residual oil on metal surfaces can act as a relatively good lubricant [^R0455].

### Advanced high-strength steel and coated sheet
- Lubricant in AHSS forming must act as an interfacial heat transfer barrier and cool the interface; extreme pressure additives keep it effective at high temperature and pressure [^R0462].
- Wet polymer-based lubricants with pressure additives used for galvanized AHSS provide an interfacial heat barrier, cooling and friction reduction [^R0462].
- Lub B had a viscosity of 2606 SUS and 13.97% solids, while Lub A had 586 SUS and 57.5% solids; applied quantity was 110 to 115 g/m2 [^R0462].
- On DP600 HDGI, Lub A showed moderate galling at 100 MPa while other coatings showed minor galling [^R0462].

### Tool steel and tool surface treatment
- On uncoated Sleipner tool steel, only the highly chlorinated heavy-duty deep drawing lubricant BWN 205 gave stable drawing force and no friction junctions; tested environmentally friendly lubricants showed scoring and pickup [^R0140].
- With a Tenifer QPQ surface-treated tool, all tested lubricants gave stable drawing forces and smooth sheet surfaces with only minor abrasive wear [^R0140].
- The manufacturer requires a forming lubricant to support at least 200 strokes without surface quality deterioration from film breakdown [^R0140].

### Aluminum
- The pre-applied dry lubricant on both aluminum alloys was mainly polyethylene glycol and polypropylene glycol base oil with additives [^R0475].
- Temperature rise up to 55 °C during serial forming may alter lubricant properties and influence aluminum formability, particularly for AA-5754-O [^R0475].

### Energy and exergy
- Lubricants for sheet metal forming are mostly based on oleic acid, with specific exergy about 41 MJ/kg [^R0537].
- About 65 g of lubricant per part gives about 2.7 MJ per cycle for SSIF and 5.3 MJ per cycle for DSIF [^R0537].
- Lubricant exergy can be neglected for conventional forming and hydroforming because those processes are optimised for lubricant quantity; in incremental forming, which is not yet lubricant-optimised, lubricant exergy input can exceed that of electricity [^R0537].

# Equations
- Lubricant exergy per cycle: $E = m \cdot e_{x}$, where $m$ is the lubricant mass per part (about 65 g) and $e_{x}$ is the specific exergy (about 41 MJ/kg for oleic-acid-based lubricants) [^R0537].

# Practical guidance
- Use heavy-duty lubricants for cold forming of nickel and cobalt alloys and choose removable types [^R0415].
- For nickel and cobalt alloys, avoid sulfur, zinc, chlorine and lead compounds that can embrittle or pit the alloy [^R0415].
- Use unpigmented mineral oils for mild forming under 10% reduction and polar lubricants such as lard or castor oil, with metallic soap, wax or extreme-pressure types for severe forming [^R0415].
- Pickle zinc-alloy-formed work in nitric acid before heat treatment [^R0415].
- Select lubricants with heat-barrier and extreme-pressure additives for AHSS, and give extra attention to lubrication and heat control [^R0462][^R0476].

# Related concepts

- [galling](/tribology/galling.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [boundary lubrication](/tribology/boundary-lubrication.md)
- [tribosystem](/tribology/tribosystem.md)
- [tenifer qpq treatment](/tribology/tenifer-qpq-treatment.md)
- [friction](/tribology/friction.md)
- [powdering](/quality_defects/powdering.md)
- [extreme pressure additive](/tribology/extreme-pressure-additive.md)
- [friction-induced temperature](/rate_temperature/friction-induced-temperature.md)
- [frictional heating](/rate_temperature/frictional-heating.md)
- [surface temperature](/tribology/surface-temperature.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)

[^R0140]: Analysis of the risk of galling in sheet metal stamping dies with drawbeads (2020), p. 6, 7, 8
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 10
[^R0415]: Forming of Nickel and Cobalt Sheet Alloys (2006), p. 5
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 200, 202
[^R0462]: Investigation of galling in forming galvanized advanced high strength steels (AHSSs) using the twist compression test (TCT) (2008), p. 1, 2, 3, 9
[^R0465]: Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets (2009), p. 1, 9
[^R0475]: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes (2021), p. 2, 3
[^R0476]: Lubrication (AHSS Application Guidelines) (2021), p. 1
[^R0537]: Exergy analysis of incremental sheet forming (2012), p. 5
