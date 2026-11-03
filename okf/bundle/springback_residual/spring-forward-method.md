---
type: Operation
title: spring forward method
description: A stress-based compensation method that imposes inverted internal stresses from the formed state onto the target geometry to obtain an updated die geometry.
tags: []
sources:
- id: R0084
  resource: /references/R0084.md
  title: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A stress-based compensation method that imposes inverted internal stresses from the formed state onto the target geometry to obtain an updated die geometry.

# Key facts

- The spring forward method calculates the tool update from the target geometry and the current stress state before springback, by imposing inverted internal forces on the target.[^R0084]
- Because springback typically occurs under high tensile stress, the inverted stresses are compressive, which can cause buckling in the spring forward step and lead to restrictions and convergence problems.[^R0084]

# Equations

- $\boldsymbol{d}^{(j+1)}=\boldsymbol{t}+u_{sf}(\boldsymbol{S}^{(j)}(\boldsymbol{d}^{(j)}))$ — Updated die geometry equals target geometry plus the spring forward mapping of the stress state S before springback.[^R0084]

# Related concepts

- [springback compensation](/springback_residual/springback-compensation.md)
- [buckling](/formability_failure/buckling.md)
- [residual stress](/springback_residual/residual-stress.md)

[^R0084]: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem (2021), p. 6
