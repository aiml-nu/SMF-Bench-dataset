---
type: Model
title: a posteriori error estimation
description: Estimating the discretisation error of a finite element solution after it is computed, giving confidence in engineering results and driving adaptive refinement.
tags: []
sources:
- id: R0577
  resource: /references/R0577.md
  title: 'Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Estimating the discretisation error of a finite element solution after it is computed, giving confidence in engineering results and driving adaptive refinement.

# Key facts

- A posteriori error estimation became popular because a priori error theory is mathematically sophisticated and rarely gives practical information for a specific mesh.[^R0577]
- The Zienkiewicz-Zhu estimator builds continuous smoothed stress and strain fields from discontinuous element values and uses their difference as the error indicator.[^R0577]
- The relative error indicator is the error indicator divided by the square root of the sum of the squared energy norm and the squared indicator, usually expressed in percent.[^R0577]

# Equations

- $\eta_h = \frac{\theta_h}{(|u_h|^2+\theta_h^2)^{1/2}}$ — relative error indicator; theta_h error indicator, |u_h| energy norm of FE solution[^R0577]
- $\theta_h = \left[\int_\Omega (\tilde\sigma_h-\sigma_h):D^{-1}:(\tilde\sigma_h-\sigma_h)\,dV\right]^{1/2}$ — error indicator from difference between smoothed and FE stress fields, D elasticity tensor[^R0577]

# Related concepts

- [error indicator](/process_design_simulation/error-indicator.md)
- [adaptive remeshing](/process_design_simulation/adaptive-remeshing.md)
- [least squares smoothing](/process_design_simulation/least-squares-smoothing.md)

[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 8, 9, 10
