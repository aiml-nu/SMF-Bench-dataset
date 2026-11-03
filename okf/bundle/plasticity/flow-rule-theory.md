---
type: Model
title: flow rule theory
description: Classical rate-based plasticity in which plastic strain increments are normal to the yield surface, solved by iterative radial return with a consistency condition; the standard approach in most sheet forming simulations.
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

Classical rate-based plasticity in which plastic strain increments are normal to the yield surface, solved by iterative radial return with a consistency condition; the standard approach in most sheet forming simulations.

# Key facts

- The flow rule method is used in the majority of numerical sheet forming simulations and gives good agreement with experiments.[^R0323]
- In the flow rule algorithm an elastic prediction is made first; if the yield function is positive, a radial return is iterated until the yield function is zero.[^R0323]
- The flow rule formulation is more computationally expensive than the incremental deformation approach because stress and strain tensors are recomputed at each plastic iteration.[^R0323]

# Equations

- $\{\dot{\varepsilon}^{pl}\} = \dot{\varepsilon}^{pl}\frac{\partial f}{\partial\{\sigma\}} = \dot{\varepsilon}^{pl}\frac{[P]\{\sigma\}}{\sigma_{eq}}$ — Generalised normal plastic flow rule; plastic strain rate is along the yield surface normal, with P the anisotropy matrix and sigma_eq the equivalent stress.[^R0323]

# Related concepts

- [incremental deformation theory](/plasticity/incremental-deformation-theory.md)
- [hill 48 yield criterion](/plasticity/hill-48-yield-criterion.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)

[^R0323]: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes (2012), p. 3, 5, 10
