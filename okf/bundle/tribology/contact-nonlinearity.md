---
type: Phenomenon
title: contact nonlinearity
description: Contact nonlinearity is the nonlinear ultrasonic and computational effect arising from frictional stick-slip and changing tool-sheet contact, which can be quantified by third harmonic amplitude and can reduce CPU time benefits of incremental forming.
tags:
- contact nonlinearity
- third harmonic
- stick-slip
- ultrasonic
- incremental forming
- cpu time
aliases:
- contact non-linearity
sources:
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
- id: R0323
  resource: /references/R0323.md
  title: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Contact nonlinearity is a nonlinear response generated at a rough contact by frictional stick-slip, measured as the third harmonic amplitude A3 [^R0025]. In sheet forming it arises from changing tool-sheet contact, and it becomes significant in incremental deformation because the contact zone follows the tool path [^R0323].

# Key facts

### Ultrasonic measurement
- The third harmonic A3 is sensitive to contact nonlinearity and peaks at a dimensionless stress of about 0.5 in numerical work [^R0025].
- The numerical model predicts no harmonic generation above a cut-off stress, whereas the experiment shows a gradual decay because asperities still slip [^R0025].
- The nonlinearity coefficient N is the ratio of third harmonic amplitude for solid-solid contact to solid-air reference; N equal to 1 means no contact nonlinearity [^R0025].

### Effect on incremental forming
- Incremental sheet forming has a localized contact zone following the tool path, giving high contact nonlinearity and few elements in the plastic domain at a time [^R0323].
- Contact non-linearities can significantly reduce the global CPU time benefit of the incremental deformation formulation [^R0323].

# Equations
- $N=\frac{A_3^{solid-solid}}{A_3^{solid-air}}=1+\frac{A_3^{contact\ interface}}{A_3^{system\ inherent}}$, where $N$ is the nonlinearity coefficient, $A_3^{solid-solid}$ is the third harmonic amplitude for solid-solid contact, and $A_3^{solid-air}$ is the solid-air reference third harmonic amplitude [^R0025].

# Practical guidance
- Contact nonlinearity can significantly reduce the CPU time benefit of the incremental deformation formulation, so its dominance should be considered when assessing computational savings [^R0323].

# Related concepts

- [stick-slip](/tribology/stick-slip.md)
- [nonlinearity coefficient](/testing_characterisation/nonlinearity-coefficient.md)
- [cut-off stress strategy](/tribology/cut-off-stress-strategy.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [incremental deformation theory](/plasticity/incremental-deformation-theory.md)
- [nakajima test](/testing_characterisation/nakazima-test.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 196, 197, 198, 204, 205
[^R0323]: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes (2012), p. 24, 25, 26
