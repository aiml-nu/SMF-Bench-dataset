---
type: Model
title: total deformation theory
description: Deformation theory in which stress is proportional to a scalar time function of the final stress; used in inverse approach deep drawing optimisation but cannot predict unloading or strain path effects.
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

Deformation theory in which stress is proportional to a scalar time function of the final stress; used in inverse approach deep drawing optimisation but cannot predict unloading or strain path effects.

# Key facts

- Total deformation theory assumes proportional stress at all times and does not account for strain path or current yield surface normality.[^R0323]
- Total deformation theory is mainly implemented in the inverse approach, which is used for deep drawing optimisation because it is cheaper than dynamic explicit solvers.[^R0323]

# Equations

- $\sigma(M,t)=c(t)\,\sigma(M,t_f)$ — Stress at material point M and time t equals an increasing scalar function c(t) times the final stress.[^R0323]

# Related concepts

- [incremental deformation theory](/plasticity/incremental-deformation-theory.md)
- [springback](/springback_residual/springback.md)

[^R0323]: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes (2012), p. 4
