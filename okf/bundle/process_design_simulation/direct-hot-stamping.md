---
type: Process
title: direct hot stamping
description: Direct hot stamping is the one-step PHS route in which a blank is heated in a furnace, formed hot and quenched inside the same die.
tags:
- hot stamping
- direct process
- press hardening
- martensite
- coating
- austenite
sources:
- id: R0434
  resource: /references/R0434.md
  title: State-of-the-Knowledge on Coating Systems for Hot Stamped Parts
- id: R0441
  resource: /references/R0441.md
  title: PHS Production Methods (AHSS Guidelines / AHSS Insights)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Direct hot stamping is the hot stamping route in which blanks are heated, then formed and quenched in one step inside the die. It is described as the most common press hardening (PHS) route. The coating is exposed to strain at temperature during forming.[^R0441][^R0434]

# Key facts

### Heating and transfer
- Blanks are heated typically in a roller hearth or multi-chamber furnace to over 900 °C to obtain a fully austenitic microstructure.[^R0441]
- Transfer from furnace to press takes 6 to 10 seconds, during which the blank may cool to about 700 °C.[^R0441]
- Forming must finish before the blank cools below about 420 °C.[^R0441]

### Quenching and cycle
- For 22MnB5, a quenching rate above 27 °C/s transforms the part to almost 100% martensite.[^R0441]
- Typical cycle times for 22MnB5 are 10 to 20 seconds depending on thickness.[^R0441]

### Coating constraints
- Zn coated blanks (GI or GA) are unsuitable because pure Zn melts near 420 °C and Zn-Fe coatings melt around 530-780 °C.[^R0441]
- Liquid Zn can fill microcracks and significantly lower fatigue strength.[^R0441]
- A common misunderstanding is corrected here: Zn-coated steel can be used in the direct process if no liquid Zn is present during forming.[^R0434]

# Practical guidance
- Keep the forming step complete before the blank drops below about 420 °C, given the 6 to 10 second transfer window.[^R0441]
- Avoid Zn coated blanks where liquid Zn could be present during forming, since it can lower fatigue strength.[^R0441][^R0434]

# Related concepts

- [indirect hot stamping](/hardening_microstructure/indirect-hot-stamping.md)
- [liquid metal induced embrittlement](/quality_defects/liquid-metal-induced-embrittlement.md)
- [martensite](/hardening_microstructure/martensite.md)
- [aluminium silicon coating](/quality_defects/aluminium-silicon-coating.md)
- [liquid metal embrittlement](/quality_defects/liquid-metal-embrittlement.md)
- [laser trimming](/tooling_equipment/laser-trimming.md)

[^R0434]: State-of-the-Knowledge on Coating Systems for Hot Stamped Parts (2012), p. 14
[^R0441]: PHS Production Methods (AHSS Guidelines / AHSS Insights) (), p. 2
