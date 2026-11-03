---
type: Phenomenon
title: sensitization
description: Sensitization is the precipitation of chromium carbides at austenitic grain boundaries during exposure in roughly the 425–900 °C range, which depletes adjacent zones of chromium and makes the steel susceptible to intergranular corrosion.
tags:
- stainless steel
- sensitization
- intergranular corrosion
- chromium carbide
- weld heat affected zone
- low carbon grades
sources:
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sensitization is the precipitation of chromium carbides at austenite grain boundaries during heating or cooling in roughly the 425–900 °C range. The carbide network leaves adjacent chromium-depleted zones with reduced corrosion resistance, which enables intergranular corrosion. Reported temperature ranges vary between sources, so both are kept below.[^R0138]

# Key facts

### Temperature range and kinetics
- Chromium carbide (Cr23C6) forms on grain boundaries in the 425–900 °C range, creating a continuous carbide network and chromium-depleted zones.[^R0138]
- Notes give slightly different ranges: 425–900 °C,[^R0138] 480–900 °C,[^R0138] and 540–900 °C.[^R0138] These sources disagree on the lower limit, and both are retained.
- In Type 304, carbide begins to form below about 900 °C, and the formation rate is very high near 850 °C.[^R0138]
- Type 304 must be cooled rapidly below about 700 °C to avoid loss of corrosion resistance.[^R0138]
- Sensitizing Type 304 with 0.042% carbon takes roughly one hour at its fastest sensitization temperature, which is far longer than typical weld thermal exposure.[^R0138]
- Short exposure to 480–900 °C can sensitize standard grades with elevated carbon, making them susceptible to intergranular corrosion in aqueous or acidic environments.[^R0138]
- Cumulative thermal cycles, including those in the heat affected zone of multi-pass welds, must be considered before stress relief because they can produce precipitation that degrades corrosion resistance.[^R0138]

### Influence of carbon and alloy grade
- Lowering carbon extends the available cooling time and slows carbide kinetics.[^R0138]
- Low-carbon L-grades (304L, 316L, 317L, 201L) delay chromium carbide precipitation during cooling, which allows hot forming and welding even on heavy sections.[^R0138][^R0138]
- Modern standard grades are typically L-grades with less than 0.03% carbon and resist sensitization during normal welding unless later thermal processing is applied.[^R0138]
- Low-carbon grades do not resist sensitization in long-term service in the critical temperature range.[^R0138]
- Unstabilized grades with more than 0.030% C should be water quenched after hot forming to prevent sensitization. Grades with less than 0.030% C or stabilized grades can be air cooled.[^R0138]
- Stabilized grades Types 321 and 347 (titanium or niobium) tie up carbon as Ti or Nb carbide so chromium stays in solution.[^R0138][^R0138]
- Stabilized grades may still suffer knife-line attack when exposed to 480–900 °C during welding.[^R0138]

### Contributing contamination
- Carbon from organic contamination dissolves into stainless steel and can cause chromium carbide sensitization.[^R0138][^R0138]

### Consequences
- Sensitization during welding or heat treatment can cause intergranular corrosion, or pitting if moderate.[^R0138]

# Practical guidance
- Specify L-grades (below 0.03% C) to avoid sensitization during welding.[^R0138]
- Use stabilized grades (321, 347) where appropriate, but specify a post-weld solution anneal followed by stabilizing heat treatment if knife-line attack is a concern.[^R0138]
- Water quench unstabilized grades above 0.030% C after hot forming.[^R0138]
- Restore corrosion resistance of sensitized material with solution annealing at 1040–1175 °C followed by rapid quenching. This must be the last thermal treatment.[^R0138]
- Consider cumulative thermal cycles, including heat affected zones of multi-pass welds, before stress relief.[^R0138]

# Related concepts

- [intergranular corrosion](/quality_defects/intergranular-corrosion.md)
- [knife-line attack](/quality_defects/knife-line-attack.md)
- [solution annealing](/hardening_microstructure/solution-annealing.md)
- [chromium carbide](/quality_defects/chromium-carbide.md)
- [low carbon grade](/hardening_microstructure/low-carbon-grade.md)
- [brazing](/quality_defects/brazing.md)
- [weld decay](/quality_defects/weld-decay.md)
- [stress relieving](/hardening_microstructure/stress-relieving.md)
- [heat affected zone](/quality_defects/heat-affected-zone.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 11, 12, 13, 28, 36, 51, 54, 56, 65
