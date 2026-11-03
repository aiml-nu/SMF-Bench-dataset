---
type: Phenomenon
title: dislocation transport
description: Motion of polar dislocation density by wave-like transport, which in the model is essential for producing spatial patterning of plastic distortion.
tags: []
sources:
- id: R0008
  resource: /references/R0008.md
  title: Microstructure in plasticity without nonconvexity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Motion of polar dislocation density by wave-like transport, which in the model is essential for producing spatial patterning of plastic distortion.

# Key facts

- Incorporating wave-propagative dislocation transport is vital for modelling spatial patterning of plastic distortion in the minimal model.[^R0008]
- Without the transport term in the plastic strain rate, the model shows yield-like behaviour but no large-scale inhomogeneity or ideal microstructure.[^R0008]
- With transport and gradient hardening but no non-monotone energy, dense dipolar walls of positive and negative dislocations separated by sparse cell-like regions develop, resembling persistent slip band structures in fatigue.[^R0008]

# Equations

- $\dot{\gamma}^p = -\left(\frac{\partial}{\partial x}V\right)\cdot... \quad \text{(conservation of Burgers vector content)}$ — Plastic strain rate from dislocation flux V and unresolved statistical dislocation rate L^p; paper form is \partial_t \gamma^p = V \,\partial_x\alpha + L^p with dislocation density \alpha=\partial_x\gamma^p[^R0008]

# Related concepts

- [gradient hardening](/hardening_microstructure/gradient-hardening.md)
- [persistent slip band](/quality_defects/persistent-slip-band.md)
- [wiggly back stress](/hardening_microstructure/wiggly-back-stress.md)

[^R0008]: Microstructure in plasticity without nonconvexity (2016), p. 1, 4, 24, 26, 34, 45
