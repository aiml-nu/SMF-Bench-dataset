---
type: Property
title: principal logarithmic strain
description: In-plane strain measure used to evaluate the strain distribution in the blank, computed from principal stretch values.
tags: []
sources:
- id: R0322
  resource: /references/R0322.md
  title: 'Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

In-plane strain measure used to evaluate the strain distribution in the blank, computed from principal stretch values.

# Key facts

- Principal logarithmic strains are the natural logarithms of the principal stretch values, where stretch is the ratio of current to reference line element length.[^R0322]
- Principal stretch values are obtained from principal in-plane Lagrangian strains as the square root of 2E+1.[^R0322]

# Equations

- $\varepsilon_1=\ln\Lambda_1,\;\varepsilon_2=\ln\Lambda_2$ — principal logarithmic strains; Lambda principal stretches[^R0322]
- $\Lambda_{1,2}=\sqrt{2E_{1,2}+1}$ — stretch from Lagrangian strain; E principal Green strains[^R0322]

# Related concepts

- [green strain tensor](/plasticity/green-strain-tensor.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)

[^R0322]: Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1) (2010), p. 28, 29
