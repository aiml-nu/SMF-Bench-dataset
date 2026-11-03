---
type: Operation
title: displacement compatible spring forward method
description: A two-step elastic finite element compensation approach combining a compatible stress state from the geometric deviation with the inverted internal stresses; it can address rotational degrees of freedom of springback.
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

A two-step elastic finite element compensation approach combining a compatible stress state from the geometric deviation with the inverted internal stresses; it can address rotational degrees of freedom of springback.

# Key facts

- The method uses two elastic finite element analyses: a compatible stress state is estimated by loading the target geometry with the current deviation, inverted, combined with the internal stresses and applied to the actual die geometry, then stress relaxation gives an updated die.[^R0084]
- The compatible stress state provides access to rotational as well as translational degrees of freedom for compensation, which matter for springback of complex components.[^R0084]

# Equations

- $\boldsymbol{d}^{(j+1)}=\boldsymbol{d}^{(j)}+u_{dc-sf}(\boldsymbol{S}_{int}^{(j)},\boldsymbol{t}-\boldsymbol{g}_n^{(j)})$ — Die update combining internal residual stresses S_int and the geometric deviation between target and springback geometry.[^R0084]

# Related concepts

- [spring forward method](/springback_residual/spring-forward-method.md)
- [residual stress](/springback_residual/residual-stress.md)
- [springback compensation](/springback_residual/springback-compensation.md)

[^R0084]: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem (2021), p. 7
