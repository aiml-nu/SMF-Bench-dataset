---
type: Defect
title: wrinkling failure
description: Buckling-type failure of the unsupported flange in metal spinning, driven by compressive circumferential stress and roller-induced residual bending moments.
tags:
- metal spinning
- wrinkling
- flange buckling
- plastic hinge
- blank thickness
- spinning failure
sources:
- id: R0387
  resource: /references/R0387.md
  title: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Wrinkling is a buckling-type failure of the unsupported flange during metal spinning. It is one of three commonly observed material failures in sheet metal spinning [^R0387]. In conventional spinning FE simulation, it begins when a plastic hinge forms between the roller and the blank edge [^R0387]. The wrinkled state is energetically favourable because it reduces bending moments and elastic strain energy [^R0387].

# Key facts

### Onset and process drivers
- Wrinkling begins when a plastic hinge forms between the roller and the blank edge in conventional spinning FE simulation [^R0387].
- Increasing roller feed per pass or feed rate increases bending stresses, which forms the plastic hinge sooner and makes wrinkling occur more quickly [^R0387].

### Geometry and thickness
- Increasing blank thickness delays the onset of wrinkling because the plastic moment is proportional to thickness squared [^R0387].
- The notes disagree on thickness: the literature cited associates increasing blank thickness, diameter or feed ratio with a greater possibility of wrinkling, and reducing thickness increases wrinkling risk [^R0387]. Both statements are retained here as reported.

# Equations
- $M_p \propto t^2$, where $M_p$ is the plastic moment and $t$ is the blank thickness [^R0387][^R0387].

# Related concepts

- [plastic hinge](/formability_failure/plastic-hinge.md)
- [residual bending moment](/springback_residual/residual-bending-moment.md)
- [roller feed per pass](/process_design_simulation/roller-feed-per-pass.md)
- [blank thickness](/process_design_simulation/blank-thickness.md)
- [metal spinning](/process_design_simulation/metal-spinning.md)

[^R0387]: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method (2015), p. 2, 4, 13, 15, 16
