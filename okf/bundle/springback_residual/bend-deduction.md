---
type: Equation
title: bend deduction
description: Bend deduction is the amount subtracted from the sum of flange lengths to obtain the correct flat pattern length.
tags:
- sheet metal
- bending
- flat pattern
- bend deduction
- bend allowance
sources:
- id: R0180
  resource: /references/R0180.md
  title: 'Design Tips for Sheet Metal Bending: Best Techniques and Practices'
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0248
  resource: /references/R0248.md
  title: 'Ultimate Guide to Metal Bending Tools: DIY and Commercial Options'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Bend deduction is the amount by which the total flat length is shorter than the sum of the flange lengths measured after bending. It is subtracted from the sum of flange lengths to obtain the correct flat pattern length. It is an alternative route to the same flat pattern result as bend allowance. [^R0180][^R0213][^R0248]

# Key facts
- Bend deduction is the amount subtracted from the total flange lengths to get the correct flat pattern. [^R0180]
- It is how much shorter the total flat length is than the sum of the flange lengths measured after bending. [^R0213]
- Bend deduction and bend allowance describe the same physical reality and give the same accurate flat pattern by different routes. [^R0248]

# Equations
- $BD = L_1 + L_2 - (BA + \text{inside bend})$, where $BD$ is bend deduction, $L_1$ and $L_2$ are flange lengths, $BA$ is bend allowance, and $\text{inside bend}$ is the inside bend term as given in the source. [^R0180]
- $L_{flat}=(OD_1+OD_2)-BD$, where $L_{flat}$ is the flat length, $OD_1$ and $OD_2$ are the two outside dimensions, and $BD$ is bend deduction. [^R0248]

# Practical guidance
- Bend deduction can be used as an alternative to bend allowance when computing flat length from outside dimensions. [^R0248]

# Related concepts

- [bend allowance](/springback_residual/bend-allowance.md)
- [k-factor](/springback_residual/k-factor.md)
- [flange length](/process_design_simulation/flange-length.md)

[^R0180]: Design Tips for Sheet Metal Bending: Best Techniques and Practices (), p. 11
[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 44
[^R0248]: Ultimate Guide to Metal Bending Tools: DIY and Commercial Options (), p. 18
