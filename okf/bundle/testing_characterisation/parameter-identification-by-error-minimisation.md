---
type: Operation
title: parameter identification by error minimisation
description: Procedure for fitting yield criterion coefficients by minimising a sum of squared relative errors between predicted and measured yield stresses and r-values.
tags: []
sources:
- id: R0035
  resource: /references/R0035.md
  title: An anisotropic yield criterion for sheet metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Procedure for fitting yield criterion coefficients by minimising a sum of squared relative errors between predicted and measured yield stresses and r-values.

# Key facts

- Solving the seven coupled non-linear equations exactly is difficult because the system has multiple solutions, so strict enforcement of all measured conditions was avoided.[^R0035]
- Instead the coefficients are found by minimising an error function summing squared ratios of predicted to experimental yield stresses and r-values in 0, 45, 90 degrees and equi-biaxial conditions.[^R0035]

# Equations

- $F(a,b,c,d,e,f,g)=\sum_i\left(\frac{x_i}{x_i^{exp}}-1\right)^2$ — Error function over the seven measured quantities x_i (yield stresses sigma_0, sigma_90, sigma_45, sigma_b and r-values r_0, r_90, r_45); F is minimised over the coefficients.[^R0035]

# Related concepts

- [anisotropic yield criterion](/plasticity/anisotropic-yield-criterion.md)
- [uniaxial tensile test](/testing_characterisation/uniaxial-tensile-test.md)
- [equi-biaxial tensile test](/testing_characterisation/equi-biaxial-tensile-test.md)

[^R0035]: An anisotropic yield criterion for sheet metals (2004), p. 2
