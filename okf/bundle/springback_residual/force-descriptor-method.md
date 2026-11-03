---
type: Operation
title: force descriptor method
description: Iterative die compensation method that applies the internal forces after forming, opposite in direction, to adjust the tool shape and reduce springback errors.
tags:
- springback
- die compensation
- force descriptor
- iterative method
- finite element
- sheet metal forming
sources:
- id: R0081
  resource: /references/R0081.md
  title: Die Surface Compensation Based on the Springback
- id: R0087
  resource: /references/R0087.md
  title: A One-step Analytical Approach for Springback Compensation in Channel Forming Process
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The force descriptor method is a die compensation approach that applies a force opposite to the internal forces remaining after forming to adjust the die shape. It is described as usable with any finite element program. In each iteration, the springback is modelled inversely by applying the internal forces to the target geometry, and the tool shape is updated accordingly [^R0081][^R0087].

# Key facts

### Performance
- The method applies an opposite force relative to the internal force after forming [^R0081].
- After 2-3 iterations, springback errors can be reduced by about 90% [^R0081].

### Limitations
- The method is general in principle but suffers convergence difficulties unless the stamping is symmetric or has small springback [^R0081].

### Iteration scheme
- Each iteration inversely models the springback by applying internal forces to the target geometry, updating the tool shape [^R0087].

# Equations
- $D_{l(i+1)} = D_t + D_{isb(i)}$: next-iteration loading geometry, where $D_{l(i+1)}$ is the loading geometry at iteration $i+1$, $D_t$ is the target displacement, and $D_{isb(i)}$ is the inverse springback displacement at iteration $i$ [^R0087].

# Practical guidance
- Expect convergence difficulties when the stamping is non-symmetric or has large springback, since the method converges reliably only for symmetric stampings or small springback [^R0081].

# Related concepts

- [die surface compensation](/springback_residual/die-surface-compensation.md)
- [springback](/springback_residual/springback.md)
- [springback compensation](/springback_residual/springback-compensation.md)

[^R0081]: Die Surface Compensation Based on the Springback (2012), p. 1
[^R0087]: A One-step Analytical Approach for Springback Compensation in Channel Forming Process (2009), p. 1
