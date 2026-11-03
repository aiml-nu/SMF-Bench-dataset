---
type: Model
title: tsai-wu failure criterion
description: Quadratic stress-based failure criterion for orthotropic materials such as composites; failure when g(sigma) is at least zero.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Quadratic stress-based failure criterion for orthotropic materials such as composites; failure when g(sigma) is at least zero.

# Key facts

- Failure occurs when a quadratic function of stress, built from a fourth-rank tensor F and second-rank tensor f, is at least zero.[^R0077]
- Failure index greater than one (f_i >= 1) predicts failure, and the safety factor is the smallest positive root of the quadratic scaling equation.[^R0077]

# Equations

- $g(\sigma)=\sigma:F\sigma+f:\sigma-1$ — Tsai-Wu failure function; F fourth-rank strength tensor (1/Pa^2), f second-rank tensor (1/Pa), sigma stress.[^R0077]
- $sf^{2}(\sigma:F\sigma)+sf\,(f:\sigma)-1=0$ — Equation for safety factor sf obtained by scaling stress until failure criterion equals zero.[^R0077]

# Related concepts

- [safety factor](/plasticity/safety-factor.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 358, 359
