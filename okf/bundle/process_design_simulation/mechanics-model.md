---
type: Model
title: mechanics model
description: Approximate analytical models of basic sheet forming operations on simple shapes, bridging basic deformation laws and finite element analysis.
tags:
- sheet metal
- mechanics model
- analytical model
- approximation
- forming analysis
- design
sources:
- id: R0573
  resource: /references/R0573.md
  title: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0575
  resource: /references/R0575.md
  title: Preface to the second edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Mechanics models of sheet forming are approximate analytical models applied to simple shapes. They are analogous to strength of materials models for bar tension, beam bending or shaft torsion in elastic design. They sit between the basic laws of sheet metal deformation and large finite element packages, and stop short of finite element analysis. [^R0575][^R0573]

# Key facts

### Nature of the models
- Mechanics models are approximate and often contain simplifying assumptions that experience has shown to be reasonable. [^R0575]
- Each basic sheet deformation process can be analysed with a mechanics model similar to elastic models of bar tension, beam bending or shaft torsion. [^R0573]

### Uses and limitations
- Users should be aware of the assumptions and limitations of approximate models, because real sheet metal designs can be much more complex than the models capture. [^R0575]
- Mechanics models are useful for conceptual design, quick calculations during detailed design, and interpreting finite element simulation results. [^R0575]
- Simple approximate calculations are usually sufficient to justify a design decision, while detailed analysis is needed later to confirm the design. [^R0573]

# Practical guidance
- Use simple approximate mechanics calculations to justify early design decisions, and reserve detailed analysis to confirm the design later. [^R0573]
- Check the assumptions and limitations of any approximate model before relying on it, since real designs can be far more complex. [^R0575]
- Use mechanics models for conceptual design, quick detailed-design checks, and to interpret finite element results. [^R0575]

# Related concepts

- [stretching](/plasticity/stretching.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [bending](/plasticity/bending.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [tensile instability](/formability_failure/tensile-instability.md)

[^R0573]: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 8
[^R0575]: Preface to the second edition - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2
