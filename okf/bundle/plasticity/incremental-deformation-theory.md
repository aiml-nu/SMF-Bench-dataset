---
type: Model
title: incremental deformation theory
description: Plasticity formulation that treats the load as proportional within a single strain increment, using a scalar time function to scale the strain increment; avoids an explicit integration scheme and can capture unloading and springback-type behaviour.
tags: []
sources:
- id: R0323
  resource: /references/R0323.md
  title: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Plasticity formulation that treats the load as proportional within a single strain increment, using a scalar time function to scale the strain increment; avoids an explicit integration scheme and can capture unloading and springback-type behaviour.

# Key facts

- In incremental deformation theory the loading is assumed proportional only during one time increment, so the total strain subincrement is proportional to a fixed strain increment.[^R0323]
- Because the strain increment is scaled by a scalar function, equivalent stress and strain variables can be used and unloading can be represented, unlike the total deformation theory.[^R0323]
- The incremental deformation algorithm does not require an integration scheme, which is its main computational advantage over the flow rule method.[^R0323]
- The incremental deformation theory agrees with the flow rule theory under proportional loading only; Lubarda (2000) showed the two are equivalent only for proportional loading.[^R0323]

# Equations

- $\sigma_B = E_{ep}\left(\varepsilon^{el}_A + \Delta\varepsilon\right)$ — Uniaxial stress at end state B from the elastic strain at A plus the strain increment, times the elasto-plastic modulus E_ep.[^R0323]
- $\{\sigma\} = \left(\left[P\right]/E_p + [C^{el}]^{-1}\right)^{-1}\{\varepsilon^*\}$ — Stress as function of the fixed trial strain eps* = elastic strain at start plus strain increment; P is anisotropy matrix, E_p plastic modulus, C_el elastic stiffness.[^R0323]

# Related concepts

- [flow rule theory](/plasticity/flow-rule-theory.md)
- [total deformation theory](/plasticity/total-deformation-theory.md)
- [hill 48 yield criterion](/plasticity/hill-48-yield-criterion.md)
- [springback](/springback_residual/springback.md)
- [stretch forming](/plasticity/stretch-forming.md)

[^R0323]: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes (2012), p. 3, 4, 6, 7, 9
