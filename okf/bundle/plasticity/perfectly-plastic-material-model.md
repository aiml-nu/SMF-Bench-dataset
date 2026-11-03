---
type: Model
title: perfectly plastic material model
description: 'Idealised material model used when only plastic effects matter: flow stress is constant at yield stress Y (or UTS) regardless of strain; the elastic-perfectly plastic variant adds an elastic slope E.'
tags: []
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Idealised material model used when only plastic effects matter: flow stress is constant at yield stress Y (or UTS) regardless of strain; the elastic-perfectly plastic variant adds an elastic slope E.

# Key facts

- In the perfectly plastic model the stress stays at Y, the material flows in compression, and it is assumed to fail in tension at this level.[^R0151]
- The elastic-perfectly plastic model adds a linear elastic loading with slope E up to Y, and is used when both elastic and plastic effects matter, such as springback.[^R0151]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [springback](/springback_residual/springback.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 27
