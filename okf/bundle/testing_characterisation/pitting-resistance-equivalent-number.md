---
type: Property
title: pitting resistance equivalent number
description: An empirical index computed from stainless steel Cr, Mo, W and N contents that ranks resistance to pitting and crevice corrosion.
tags:
- stainless steel
- pitting
- crevice corrosion
- PREN
- corrosion resistance
- alloy selection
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
The pitting resistance equivalent number (PREN) is an empirical index that ranks the pitting resistance of stainless steels from their chromium, molybdenum, tungsten and nitrogen contents[^R0138]. Higher PREN values indicate greater pitting resistance[^R0138]. It is used to rank and select grades for chloride environments[^R0138].

# Key facts
- PREN is calculated as %Cr + 3.3(%Mo + 0.5%W) + 16(%N); higher values indicate greater pitting resistance[^R0138].
- Typical PREN of standard 304 is 18-20 and of 316L is 24-26, while the highly alloyed S31266 reaches 48-59[^R0138].
- If a stainless steel with a given PREN fails by pitting or crevice corrosion in an environment, a grade with a higher PREN is needed; a grade with a lower PREN would almost certainly also fail[^R0138].
- PREN ignores intermetallic phases, improper heat treatment, poor surface condition and poor post-fabrication cleaning, so it should be used only as an indicator of potential performance[^R0138].
- PREN should not be used where general corrosion is the likely mechanism[^R0138].

# Equations
- $\mathrm{PREN} = \%\mathrm{Cr} + 3.3(\%\mathrm{Mo} + 0.5\%\mathrm{W}) + 16(\%\mathrm{N})$, where %Cr, %Mo, %W and %N are alloy contents in weight percent; the weights describe the relative contribution of each element to pitting resistance[^R0138][^R0138].

# Practical guidance
- A grade with the same or higher PREN as an unavailable preferred grade is a good strategy for finding the most economical alternative[^R0138].
- Use PREN as a screening indicator and not as a sole predictor of performance[^R0138].

# Related concepts

- [high performance austenitic stainless steel](/hardening_microstructure/high-performance-austenitic-stainless-steel.md)
- [molybdenum](/hardening_microstructure/molybdenum.md)
- [nitrogen](/hardening_microstructure/nitrogen.md)
- [pitting corrosion](/quality_defects/pitting-corrosion.md)
- [crevice corrosion](/quality_defects/crevice-corrosion.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 6, 7, 24, 25
