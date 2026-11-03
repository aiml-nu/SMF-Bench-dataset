---
type: Operation
title: displacement adjustment method
description: Displacement adjustment method is an iterative die/tool compensation approach that displaces the tool surface opposite to springback by a scaled shape deviation between target and springback geometry.
tags:
- springback
- die compensation
- displacement adjustment
- iterative compensation
- tool geometry
- sheet metal forming
sources:
- id: R0083
  resource: /references/R0083.md
  title: 'Springback Compensation: Fundamental Topics and Practical Application'
- id: R0084
  resource: /references/R0084.md
  title: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem
- id: R0085
  resource: /references/R0085.md
  title: 'Numerical Product Design: Springback Prediction, Compensation and Optimization'
- id: R0087
  resource: /references/R0087.md
  title: A One-step Analytical Approach for Springback Compensation in Channel Forming Process
- id: R0091
  resource: /references/R0091.md
  title: The development of a finite elements based springback compensation tool for sheet metal products
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The displacement adjustment method is a compensation algorithm that reverses the springback shape change, scales it by a compensation factor and applies it to the tool geometry. It displaces the tool surface opposite to the springback direction by the deviation between desired and springback shape. Most algorithms in the literature are based on it.[^R0091][^R0083][^R0084][^R0085]

# Key facts

### Principle
- The surface of the tools is displaced by the distance between the produced and desired shape, in the direction opposite to the springback deformation.[^R0091]
- It mathematically describes the intuitive compensation used by process engineers.[^R0083]
- It moves the tool surface opposite to the direction in which the product springs back.[^R0085]
- The shape error (target y coordinates minus springback y coordinates) is added to the current die shape each iteration until tolerance is met.[^R0087]

### Compensation factor
- The compensation factor is generally negative, typically between -2.5 and -1.0.[^R0091]
- The scalar compensation factor beta controls the amount of die adjustment and strongly influences convergence behaviour.[^R0084]
- Springback generally increases when tools are compensated, so tools must be over-compensated via an overbending factor.[^R0085]

### Iteration
- Applying the method iteratively with a new FE simulation each time significantly improves results; it stops when the shape error falls below tolerance or the geometry converges.[^R0091]
- Each iteration can use the remaining difference between desired and actual blank shape instead of the springback deformation.[^R0083]
- Iterative application improves geometrical accuracy; for an industrial front fender the maximum shape deviation was reduced from 22 mm to 2.1 mm, mostly below 0.25 mm.[^R0083]

### Limitations and variants
- The original method defines the shape modification only on blank mesh nodes, so it cannot directly be applied to tool meshes or CAD geometry.[^R0091]
- Smooth displacement adjustment approximates the shape deviation field with a smooth function to keep tool surfaces smooth over iterations.[^R0085]
- Enhancements focus on measurement direction and material point correspondence; the method has also been applied in bulk forming and additive manufacturing.[^R0084]

# Equations
- Iterative tool compensation: $C_{n+1}=C_n-(S_n-R)$, where $C_n$ is the current tool geometry, $C_{n+1}$ the next tool geometry, $S_n$ the springback mesh and $R$ the fixed reference mesh.[^R0083]
- Die update: $\boldsymbol{d}^{(j+1)}=\boldsymbol{d}^{(j)}+\beta(\boldsymbol{t}-\boldsymbol{g}_n^{(j)})$, where $\boldsymbol{d}$ is die geometry, $\boldsymbol{t}$ target geometry, $\boldsymbol{g}_n^{(j)}$ springback geometry at iteration $j$, and $\beta$ the scalar compensation factor.[^R0084]
- Compensated node position: $c_i = r_i + a\,(r_i - s_i)$, where $c_i$ is the compensated node, $r_i$ reference node, $s_i$ springback node and $a$ the compensation factor (negative, about -1 to -2.5).[^R0091]
- Iterative update: $C_{t+1} = C_t + a\,(R - S_t)$, where $C$ is compensated geometry, $R$ reference geometry and $S_t$ springback geometry at iteration $t$.[^R0091]
- Stopping criterion: $\max|R - S_t| < \varepsilon_1$, where $\varepsilon_1$ is the tolerance on maximum deviation.[^R0091]

# Practical guidance
- Use an over-compensation (overbending) factor, since springback generally increases when tools are compensated.[^R0085]
- Use a negative compensation factor, typically between -2.5 and -1.0.[^R0091]
- Iterate with a new FE simulation each step until the shape error falls below tolerance or the geometry converges.[^R0091]
- Use smooth approximation of the deviation field to keep tool surfaces smooth over iterations.[^R0085]

# Related concepts

- [springback compensation](/springback_residual/springback-compensation.md)
- [compensation factor](/springback_residual/compensation-factor.md)
- [iterative compensation](/springback_residual/iterative-compensation.md)
- [overbending factor](/springback_residual/overbending-factor.md)
- [smooth displacement adjustment method](/springback_residual/smooth-displacement-adjustment-method.md)

[^R0083]: Springback Compensation: Fundamental Topics and Practical Application (2006), p. 1, 3, 4
[^R0084]: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem (2021), p. 6
[^R0085]: Numerical Product Design: Springback Prediction, Compensation and Optimization (2008), p. 6
[^R0087]: A One-step Analytical Approach for Springback Compensation in Channel Forming Process (2009), p. 2
[^R0091]: The development of a finite elements based springback compensation tool for sheet metal products (2005), p. 3, 4
