---
type: Material
title: 22MnB5 steel
description: 22MnB5 is a boron-manganese heat-treatable steel widely used for hot stamped, press-hardened automotive structural parts.
tags:
- 22mnb5
- hot stamping
- press hardening
- boron steel
- martensite
- hardenability
aliases:
- 22MnB5 boron steel
sources:
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0434
  resource: /references/R0434.md
  title: State-of-the-Knowledge on Coating Systems for Hot Stamped Parts
- id: R0437
  resource: /references/R0437.md
  title: Hot stamping of ultra-high strength steel parts
- id: R0546
  resource: /references/R0546.md
  title: Ecological and Economic Feasibility of Inductive Heating for Sustainable Press Hardening Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
22MnB5 is a low-alloy boron-manganese steel, described as the most common quenchable grade for hot stamping and press hardening. It is a boron-alloyed C-Mn steel hardened by martensitic quenching, with boron and manganese increasing hardenability and strength [^R0434][^R0437][^R0546]. It is widely used for press hardened automotive structural and safety parts [^R0431].

# Key facts

### Composition
- Typical composition is about 0.22 wt% C, 0.23 wt% Si, 1.2 wt% Mn, 0.16 wt% Cr, 0.002 wt% B, 0.04 wt% Al and 0.03 wt% Ti [^R0434].
- Other sources describe the boron content as about 0.05 wt% and the carbon content as about 0.2 wt%, and list Cr, Mo, Nb, Ti and V as micro-alloying elements [^R0437][^R0431]. These boron values disagree (0.002 wt% versus about 0.05 wt%) and are both retained here.
- Al and Ti additions suppress BN formation by forming AlN or TiN precipitates instead [^R0434].

### Alloying roles
- Carbon acts as an austenite stabilizer and strengthens martensite by interstitial solute strengthening [^R0434].
- Manganese retards most austenite decomposition [^R0434].
- Boron increases hardenability by retarding ferrite nucleation at austenite grain boundaries [^R0434].
- Boron and manganese together reduce the required cooling rate and increase attainable strength [^R0546].

### As-delivered and cooling behaviour
- As delivered, the steel is about 73-77 wt% ferrite and 23-27 wt% pearlite [^R0437].
- Martensite forms above a cooling rate of about 30 C/s, while bainite or ferrite forms below that rate, giving lower strength and hardness [^R0437].
- A cooling rate above 25 K/s is stated to be sufficient to form a high-strength martensitic structure [^R0546]. This differs from the 30 C/s threshold above and both are retained.

### Processing and properties
- Industrial press hardening heats the steel to 900 to 950 °C [^R0546].
- A longer austenitisation time combined with a lower austenitisation temperature gives a finer microstructure after hot stamping [^R0437].
- After press hardening, the steel reaches a tensile strength of about 1500 MPa and an elongation at fracture of about 5% [^R0546].
- Flow curves in the austenitic condition depend strongly on temperature and strain rate, and realistic flow behaviour can be modelled [^R0431].
- Forming combined with hardening makes 22MnB5 suitable for safety-relevant components, including penetration protection in the passenger cabin [^R0431].

# Practical guidance
- Use a longer austenitisation time with a lower austenitisation temperature to obtain a finer microstructure after hot stamping [^R0437].
- Ensure cooling exceeds the martensite threshold (about 25 to 30 K/s per the sources) to avoid bainite or ferrite and obtain high strength [^R0437][^R0546].

# Related concepts

- [hot stamping](/hardening_microstructure/hot-stamping.md)
- [martensite](/hardening_microstructure/martensite.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [critical cooling rate](/hardening_microstructure/critical-cooling-rate.md)
- [martensitic transformation](/hardening_microstructure/martensitic-transformation.md)
- [hydrogen embrittlement](/formability_failure/hydrogen-embrittlement.md)
- [press hardening](/hardening_microstructure/press-hardening.md)
- [aluminium silicon coating](/quality_defects/aluminium-silicon-coating.md)

[^R0431]: A review on hot stamping (2010), p. 14, 15
[^R0434]: State-of-the-Knowledge on Coating Systems for Hot Stamped Parts (2012), p. 1, 2
[^R0437]: Hot stamping of ultra-high strength steel parts (2017), p. 2
[^R0546]: Ecological and Economic Feasibility of Inductive Heating for Sustainable Press Hardening Processes (2023), p. 3
