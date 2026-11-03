---
type: Phenomenon
title: solid solution hardening
description: Solution hardening raises flow strength by dissolved alloy atoms that increase friction stress and dislocation pileup capacity in the matrix.
tags:
- solution hardening
- friction stress
- magnesium
- aluminum alloys
- ferrite
- dislocations
sources:
- id: R0349
  resource: /references/R0349.md
  title: Study of Bauschinger Effect in Various Spring Steels
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Solution hardening is strengthening of a metal matrix by dissolved alloy atoms. In the notes, dissolved silicon strengthens ferrite so that it can hold more dislocations per pileup, and dissolved magnesium raises the friction stress of 5000 series aluminum alloys. The effect is described as roughly linear with solute content for Mg. [^R0413][^R0349]

# Key facts

### Magnesium in 5000 series alloys
- The friction stress increases linearly with Mg content, at about 15.5 MPa per wt.% Mg. [^R0413]
- Pure aluminum has a friction stress of around 10 MPa, which is the approximate zero-Mg intercept. [^R0413]

### Ferrite matrix with silicon
- Silicon and other alloy elements raise the strength of the ferrite matrix in which carbides are embedded, allowing it to hold more dislocations per pileup. [^R0349]
- Strengthening of ferrite by dissolved alloy atoms such as silicon raises dislocation pileup strength and the Bauschinger effect. [^R0349]

# Equations
- $\sigma_0 = 15.5 \cdot (wt\%\,Mg)$, where $\sigma_0$ is the solution hardening friction stress in MPa and $wt\%\,Mg$ is the magnesium content in weight percent. [^R0413]

# Related concepts

- [silicon alloying](/hardening_microstructure/silicon-alloying.md)
- [dislocation pile-up](/hardening_microstructure/dislocation-pile-up.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [hall-petch relationship](/hardening_microstructure/hall-petch-relationship.md)
- [luders elongation](/formability_failure/luders-elongation.md)
- [work hardening](/hardening_microstructure/work-hardening.md)

[^R0349]: Study of Bauschinger Effect in Various Spring Steels (1998), p. 84
[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 4
