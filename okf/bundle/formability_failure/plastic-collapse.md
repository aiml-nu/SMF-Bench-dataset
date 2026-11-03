---
type: Defect
title: plastic collapse
description: Structural failure mode in which stress exceeds the yield criterion over a region of a component, governed mainly by primary stresses.
tags:
- plastic collapse
- yield criterion
- primary stress
- residual stress
- net section
- crack-like flaw
sources:
- id: R0304
  resource: /references/R0304.md
  title: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plastic collapse is a structural failure mode in which stress exceeds the yield criterion over a sub-domain of a component. Primary stresses from imposed loads drive it, while secondary self-equilibrating misfit stresses are generally treated as not contributing. Whether self-equilibrating residual stresses contribute depends on the flaw size relative to their length scale.[^R0304][^R0311]

# Key facts

### Definition and stress types
- Plastic collapse occurs when stress exceeds the yield criterion over a sub-domain of the component.[^R0304]
- Primary stresses come from imposed loads.[^R0304]
- Secondary stresses are self-equilibrating misfit stresses, such as weld residual stresses.[^R0304]

### Role of secondary and residual stresses
- Secondary stresses caused by internal misfit do not contribute to plastic collapse because large plastic deformation overwrites the eigenstrains.[^R0311]
- Self-equilibrating residual stresses over the whole structure may still cause plastic collapse in the net section around a crack-like flaw.[^R0304]
- Self-equilibrating residual stresses should be treated as primary stresses when the flaw is small relative to the residual stress length scale.[^R0311]
- The two sources disagree on whether secondary stresses contribute: one states the net-section residual contribution, the other states secondary stresses generally do not. Both statements are retained, with the flaw-size condition deciding which applies.[^R0304][^R0311]

# Practical guidance
- When a crack-like flaw is small relative to the residual stress length scale, treat self-equilibrating residual stresses as primary stresses in the collapse assessment.[^R0311]
- For a crack-like flaw, check the net section around the flaw for collapse, since self-equilibrating residual stresses may contribute there.[^R0304]

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [fracture](/formability_failure/fracture.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0304]: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria (2018), p. 8
[^R0311]: Residual stress and its role in failure (2007), p. 32
