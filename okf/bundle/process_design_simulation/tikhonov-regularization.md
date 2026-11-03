---
type: Model
title: tikhonov regularization
description: A framework for solving ill-posed problems by adding a regularisation term to the data-fit term, weighted by a scalar; used to add desired solution features such as process robustness in springback compensation.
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

A framework for solving ill-posed problems by adding a regularisation term to the data-fit term, weighted by a scalar; used to add desired solution features such as process robustness in springback compensation.

# Key facts

- Tikhonov regularisation treats an ill-posed problem by combining a data term with a regularisation term that adds information to condition the formulation.[^R0084]
- A scalar weighting factor balances the data term against the regularisation term; in the compensation context the regularisation can enforce features such as robustness beyond the data fit.[^R0084]
- Multistage forming processes can be seen as underdetermined problems with infinitely many solutions, which places them in the class of ill-posed problems.[^R0084]

# Equations

- $\boldsymbol{x}:=\arg\min_{\boldsymbol{x}}\left(D(\boldsymbol{A},\boldsymbol{x},\boldsymbol{B})+\alpha R(\boldsymbol{x})\right)$ — D is the data term, R the regularisation term, alpha the scalar weight, x the unknowns, A the model, B the data.[^R0084]

# Related concepts

- [springback compensation](/springback_residual/springback-compensation.md)
- [well-posed problem](/process_design_simulation/well-posed-problem.md)
- [process robustness](/process_design_simulation/process-robustness.md)

[^R0084]: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem (2021), p. 3
