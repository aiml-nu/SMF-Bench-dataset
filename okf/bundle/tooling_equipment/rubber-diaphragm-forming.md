---
type: Process
title: rubber diaphragm forming
description: Sheet forming process in which a sealed rubber diaphragm acts as an elastic die and a pressurised liquid transfers force so the blank conforms to a rigid punch or die.
tags:
- sheet metal forming
- rubber diaphragm
- hydroforming
- fluid forming
- deep drawing
- tooling
sources:
- id: R0354
  resource: /references/R0354.md
  title: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform
- id: R0479
  resource: /references/R0479.md
  title: 'Rubber-Pad Forming and Hydroforming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Rubber diaphragm forming is a sheet forming process in which a rubber diaphragm acts as an elastic female die (or punch) and a liquid transfers pressure so the sheet conforms to a rigid punch (or die)[^R0354]. The diaphragm is sealed in a self-contained unit that transmits fluid pressure to the blank, and a telescopic ram system controls dome pressure and punch draw[^R0479].

# Key facts

### Tooling and cost
- Requires only a single rigid die, with the opposing side replaced by a flexible diaphragm, which significantly reduces tooling time and cost and suits low-volume or complex parts[^R0354].
- Interchangeable domes take about 20 min to change; a smaller dome gives a higher maximum forming pressure and avoids wasteful use of an oversized dome for small parts[^R0479].

### Material and forming behaviour
- Uniform pressure from the flexible medium minimises localised stress concentration, allowing forming of low-ductility materials such as titanium alloys, aluminium alloys and composites[^R0354].

### Surface quality
- Soft contact between diaphragm and sheet avoids surface scratches, reducing polishing or painting costs[^R0354].
- A hand-laid cushion is often placed between blank and diaphragm to reduce abrasion[^R0354].

### Equipment and capacity
- The ASEA Quintus deep-drawing fluid forming technique is a variation of the SAAB rubber-diaphragm method using two telescopic rams: an outer ram controls dome pressure and an inner ram regulates punch draw length[^R0479].
- Fluid form units are available for pressures between 50 and 200 MPa (7.3 and 29 ksi) for each press size; a 27 MN press set ranges from an 800 mm unit at 60 MPa to a 450 mm unit at 190 MPa[^R0479].
- Diameters up to 2000 mm can be formed from blanks 0.1 to 16 mm thick, with draw ratios up to 3:1 in one operation[^R0479].

### Pressure control
- Dome pressure is controlled by reading a paper cam of pressure versus draw depth with 96 photocells, which drives an electrohydraulic valve regulating a much lower counteracting oil pressure in the outer cylinder[^R0479].
- Controlling this low counteracting pressure gives greater accuracy and reliability than controlling dome pressure directly[^R0479].

### Simulation
- AutoForm has no dedicated module for this process, so diaphragm pressure is modelled as a uniformly distributed hydraulic pressure applied directly to the sheet surface[^R0354].

# Equations
- No equations are given in the source notes.

# Practical guidance
- Use a smaller dome for small parts to achieve higher maximum forming pressure and avoid wasteful use of an oversized dome[^R0479].
- Place a hand-laid cushion between blank and diaphragm to reduce abrasion[^R0354].
- Control the low counteracting oil pressure rather than dome pressure directly for greater accuracy and reliability[^R0479].

# Related concepts

- [springback](/springback_residual/springback.md)
- [equivalent hydraulic loading method](/process_design_simulation/equivalent-hydraulic-loading-method.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [cover plate pressure](/springback_residual/cover-plate-pressure.md)
- [fluid forming press](/tooling_equipment/fluid-forming-press.md)
- [draw ratio](/formability_failure/draw-ratio.md)

[^R0354]: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform (2025), p. 3, 4, 7
[^R0479]: Rubber-Pad Forming and Hydroforming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 10
