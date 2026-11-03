---
type: Material
title: rigid-plastic material
description: An idealised material model that neglects elastic strain and hardening, treating deformation as purely plastic once yield is reached.
tags:
- rigid plastic
- material model
- yield
- limit analysis
- springback
- plasticity
aliases:
- rigid plastic material
sources:
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The rigid plastic material is an idealisation that ignores elastic strain and deforms only plastically once the yield stress is reached. In its perfectly plastic form it has no hardening, so the stress-strain curve is flat after yielding [^R0051]. It is widely used in limit analysis and is adequate for most bulk and sheet forming simulations, where plastic strains dominate [^R0317].

# Key facts

### Applicability
- Plastic strains usually outweigh elastic strains in metal forming, so a rigid-plastic or rigid-viscoplastic idealisation is commonly acceptable [^R0317].
- The model is an idealised material that deforms without elastic strain once the yield stress is reached and has no hardening, used in limit analysis [^R0051].

### Limitations
- Springback requires a full elastic-plastic description, because elastic stresses in the bent midlayer cause the sheet to bend back [^R0317].

### Assumptions
- Rigid-perfectly plastic behaviour assumes no elastic strain and no hardening [^R0051].

# Equations
No equations are given in the source notes.

# Practical guidance
- Use a rigid-plastic or rigid-viscoplastic idealisation when plastic strains dominate, as is commonly the case in metal forming [^R0317].
- Do not use the rigid-plastic idealisation when springback must be predicted; use a full elastic-plastic description instead [^R0317].

# Related concepts

- [limit analysis](/plasticity/limit-analysis.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [springback](/springback_residual/springback.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 27, 28
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 234, 239
