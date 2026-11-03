---
type: Model
title: schaeffler diagram
description: Diagram predicting as-solidified weld metal phase balance (austenite, ferrite, martensite) from nickel and chromium equivalents.
tags: []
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

Diagram predicting as-solidified weld metal phase balance (austenite, ferrite, martensite) from nickel and chromium equivalents.

# Key facts

- Nickel equivalent is calculated as %Ni + 30%C + 0.5%Mn + 30%N and chromium equivalent as %Cr + %Mo + 1.5%Si + 0.5%Nb.[^R0138]
- A typical 6% Mo HPASS plots in the single-phase austenite region near the no-ferrite line, while a Type 304 plots just inside the two-phase austenite plus ferrite region.[^R0138]
- The Schaeffler diagram predicts the phases present in a weld from its composition, and can be used with estimated dilution to check for martensite and ferrite in dissimilar welds.[^R0138]

# Equations

- $Ni_{eq} = \%Ni + 30\%C + 0.5\%Mn + 30\%N$ — Nickel equivalent: weighted sum of austenite-forming elements used to place a composition on the Schaeffler diagram[^R0138]
- $Cr_{eq} = \%Cr + \%Mo + 1.5\%Si + 0.5\%Nb$ — Chromium equivalent: weighted sum of ferrite-forming elements used on the Schaeffler diagram[^R0138]

# Related concepts

- [delta ferrite](/hardening_microstructure/delta-ferrite.md)
- [austenitic stainless steel](/hardening_microstructure/austenitic-stainless-steel.md)
- [dissimilar metal welding](/quality_defects/dissimilar-metal-welding.md)
- [martensite](/hardening_microstructure/martensite.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 10, 11, 62
