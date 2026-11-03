---
type: Defect
title: liquid metal embrittlement
description: Liquid metal embrittlement is intergranular cracking caused by low-melting-point metals such as zinc, lead or copper penetrating grain boundaries of a base metal, typically at high temperature.
tags:
- liquid metal embrittlement
- LME
- zinc coating
- hot forming
- intergranular cracking
- fatigue
sources:
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
- id: R0441
  resource: /references/R0441.md
  title: PHS Production Methods (AHSS Guidelines / AHSS Insights)
- id: R0442
  resource: /references/R0442.md
  title: Coatings for PHS (AHSS Guidelines / AHSS Insights)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Liquid metal embrittlement (LME) is a cracking mechanism in which low melting point metals such as copper, lead and zinc penetrate the grain boundaries of a base metal at high temperature, causing intergranular cracking. In sheet metal hot forming of Zn-coated steel, liquid zinc is the main source of this effect. The resulting microcracks can reduce fatigue strength.

# Key facts

### Mechanism in Zn-coated steel
- Microcracks start at austenite grain boundaries in the alpha-Fe(Zn) layer; liquid Zn then diffuses along the cracks, and after quenching forms a brittle Gamma-Fe3Zn10 phase. [^R0442]
- Liquid Zn can fill microcracks and lower fatigue strength significantly. [^R0441]
- Microcracks less than 10 μm deep do not affect fatigue strength of the part. [^R0442]

### Other sources of contamination
- Surface contamination with lead, copper or zinc can penetrate grain boundaries during annealing or welding, causing liquid metal embrittlement and intergranular cracking. [^R0138]
- Contact with copper tooling or backing bars can transfer copper to stainless steel; rubbing stainless on copper should be avoided. [^R0138]

# Practical guidance
- Avoid LME by forming without liquid Zn, for example by indirect or pre-cooled processes, by reducing stress, or by reducing material susceptibility. [^R0442]
- LME is avoided if forming occurs in the absence of liquid zinc. [^R0441]
- Avoid rubbing stainless steel on copper. [^R0138]

# Related concepts

- [solution annealing](/hardening_microstructure/solution-annealing.md)
- [welding](/tooling_equipment/welding.md)
- [pre-cooled direct process](/hardening_microstructure/pre-cooled-direct-process.md)
- [galvannealed coating](/tribology/galvannealed-coating.md)
- [zinc-based coating](/hardening_microstructure/zinc-based-coating.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 52, 56, 58
[^R0441]: PHS Production Methods (AHSS Guidelines / AHSS Insights) (), p. 2, 4
[^R0442]: Coatings for PHS (AHSS Guidelines / AHSS Insights) (), p. 6, 7
