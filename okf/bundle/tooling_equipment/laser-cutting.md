---
type: Operation
title: laser cutting
description: Thermal cutting of sheet metal by a focused high-power laser beam, usually with a coaxial gas jet that melts and ejects material to form a narrow kerf.
tags:
- laser cutting
- thermal cutting
- kerf
- trimming
- fiber laser
- sheet metal
sources:
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
- id: R0141
  resource: /references/R0141.md
  title: 'Metalforming Design Handbook: Cost Effective Design Principles'
- id: R0225
  resource: /references/R0225.md
  title: 'Sheet Metal Bending: Definition, Purpose, How It Works, Advantages, and Examples'
- id: R0226
  resource: /references/R0226.md
  title: 'Sheet Metal Fabrication: Process, Hazards, and Safe Work Practices'
- id: R0355
  resource: /references/R0355.md
  title: Dynamic Phenomena and Quality Defects in Laser Cutting
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0437
  resource: /references/R0437.md
  title: Hot stamping of ultra-high strength steel parts
- id: R0543
  resource: /references/R0543.md
  title: Scrap, carbon and cost savings from the adoption of flexible nested blanking
- id: R0547
  resource: /references/R0547.md
  title: 'Environmental impact assessment and comparative analysis of hot stamping and cold stamping processes: a cradle-to-gate lifecycle assessment study'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Laser cutting is a non-contact thermal cutting process in which a focused high-power laser beam and a coaxial gas jet melt and eject material along a path to form a kerf [^R0355][^R0138]. The process is accurate for irregular profiles and prototypes and is used for trimming blanks and formed parts [^R0226][^R0547]. Its thickness and material limits depend on the equipment and material [^R0138][^R0141].

# Key facts

### Process mechanism
- The laser beam and sharply focused gas jet impinge on the workpiece, forming a thin molten layer through the full thickness; this layer acts as the cutting tool, where laser absorption, reaction heat, melting and melt ejection occur [^R0355].
- Process gas is usually an oxygen and nitrogen mixture that deviates from air composition; oxygen reacts with the melt and generates additional heat [^R0355].
- A nitrogen jet prevents oxidation and loss of corrosion resistance; nitrogen pressure must rise with thickness and is higher than the oxygen pressure used for carbon steel [^R0138].
- At the momentary end of the kerf, the process melts the metal while nitrogen blows melt out of the kerf [^R0138][^R0355].

### Operating modes
- CW operation is faster and gives a smoother edge but is less accurate due to thermal workpiece expansion [^R0141].
- Pulsed mode generates less heat for close-tolerance cutting but leaves a finely serrated edge [^R0141].

### Capability and limits
- Current laser equipment can cut stainless steel up to about 12 mm thick, which is the main limitation versus plasma cutting [^R0138].
- Compared with plasma cutting, laser cutting gives much higher speeds, narrow kerfs and high quality edges that often need no further preparation [^R0138].
- Laser cut through-features can be about 1/6 to 1/8 the size achievable by die piercing [^R0141].
- Minimum hole size is 0.010 in. at 0.075 in. thickness and 0.030 in. at 0.156 to 0.187 in. thickness [^R0141].
- Laser beam edge taper makes the exit-side hole smaller than the entrance side [^R0141].
- Laser cutting causes localized case hardening of heat treatable steels, complicating later tapping or reaming [^R0141].
- Aluminium, zinc and lead reflect light when molten, and aluminium and copper alloys conduct heat away, so they need more laser power than mild or stainless steel [^R0141].
- Historically laser cutting was limited to small volumes because of cut quality and the long time needed to manoeuvre the cutting head [^R0543].
- Fibre laser cutting now reaches speeds close to press blanking, enabling flexible nesting for automotive blanks [^R0543][^R0547].
- A 25-component, 500,000 car automotive job would take 3400 h on a 2-head laser blanking system versus 2100 h with a conventional press system, using similar power and fewer staff [^R0543].

### Quality and production
- Laser cutting reduces the time needed to prepare sheet for bending and gives tight-tolerance edges usable as reference data for the press brake [^R0225].
- Laser cutting reduces cutting errors, improving repeatability and reducing variability, which yields fewer scrap parts [^R0225].
- Laser-cut bent parts can have a tolerance of about plus or minus 0.1 mm [^R0225].
- Drawbacks include large initial machine cost, need for highly skilled labour, risk of harmful fumes and high energy consumption [^R0225].

### Energy
- For thin sheets, fiber laser technology reduced specific process energy of cutting by at least one half compared with CO2 laser equipment [^R0406].
- In a 4.5 kW CO2 laser, the chiller unit accounted for more than 50% of the energy demand, contrary to the assumption that the laser source dominates [^R0406].
- Lower laser input power in fiber systems reduces cooling requirements and energy losses, lowering both laser and chiller energy [^R0406].
- Laser cutting removes the need for two additional trimming tools and is reported to have minimal waste and low energy use [^R0547].

### Hot stamped parts
- Laser cutting is the most common method for trimming hot stamped parts because the material is too strong for conventional blanking and the process causes no tool wear [^R0431].
- Hot-stamped parts are too hard for shearing, so laser cutting is generally used after quenching, which lowers productivity [^R0437].

# Equations
No equations are given in the source notes.

# Practical guidance
- Reported study assumptions: a 4 kW laser with a 10 s cycle time for both the initial blank trim and final part trim, with about 10% of starting sheet thickness trimmed to make the blank and 25% cut after forming, and off-cuts returned to the production loop and recycled [^R0547].
- Use nitrogen pressure that rises with thickness for stainless steel to prevent oxidation [^R0138].
- Pulsed mode is preferred when close-tolerance cutting is needed, while CW mode is preferred for speed and smoother edges [^R0141].

# Related concepts

- [plasma cutting](/tooling_equipment/plasma-cutting.md)
- [heat affected zone](/quality_defects/heat-affected-zone.md)
- [sheet metal bending](/plasticity/sheet-metal-bending.md)
- [dimensional tolerance](/quality_defects/dimensional-tolerance.md)
- [cutting](/tooling_equipment/cutting.md)
- [molten layer dynamics](/process_design_simulation/molten-layer-dynamics.md)
- [striation](/quality_defects/striation.md)
- [dross](/quality_defects/dross.md)
- [heat conduction](/process_design_simulation/heat-conduction.md)
- [specific process energy](/economics_sustainability/specific-process-energy.md)
- [chiller](/economics_sustainability/chiller.md)
- [hot stamping](/hardening_microstructure/hot-stamping.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 45
[^R0141]: Metalforming Design Handbook: Cost Effective Design Principles (2007), p. 34, 35, 36
[^R0225]: Sheet Metal Bending: Definition, Purpose, How It Works, Advantages, and Examples (2023), p. 5, 6, 9, 10
[^R0226]: Sheet Metal Fabrication: Process, Hazards, and Safe Work Practices (), p. 3
[^R0355]: Dynamic Phenomena and Quality Defects in Laser Cutting (2011), p. 1, 2
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 156
[^R0431]: A review on hot stamping (2010), p. 12
[^R0437]: Hot stamping of ultra-high strength steel parts (2017), p. 9
[^R0543]: Scrap, carbon and cost savings from the adoption of flexible nested blanking (2019), p. 2, 3
[^R0547]: Environmental impact assessment and comparative analysis of hot stamping and cold stamping processes: a cradle-to-gate lifecycle assessment study (2024), p. 5, 8
