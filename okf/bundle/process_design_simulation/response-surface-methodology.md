---
type: Model
title: response surface methodology
description: Response surface methodology is a statistical approximate optimisation approach that fits low-order polynomial or kriging surrogate models to simulation or experimental responses and then optimises over the surrogate.
tags:
- response surface
- metamodel
- surrogate model
- optimisation
- polynomial regression
- kriging
aliases:
- response surface method
sources:
- id: R0085
  resource: /references/R0085.md
  title: 'Numerical Product Design: Springback Prediction, Compensation and Optimization'
- id: R0088
  resource: /references/R0088.md
  title: A method for modifying the forming tool geometry in order to compensate for springback effects
- id: R0089
  resource: /references/R0089.md
  title: Optimization strategies and statistical analysis for springback compensation in sheet metal forming
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0496
  resource: /references/R0496.md
  title: A review of process advancement of novel metal spinning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Response surface methodology fits a surrogate model, typically a low-order polynomial or a kriging model, to a set of finite element or simulation response points. The metamodel is then optimised in place of the expensive simulation, giving an approximate optimum. It has been applied to tool design, reliability analysis, springback compensation and spinning parameter selection.

# Key facts

### Model form and scope
- Fits polynomial regression or Universal Kriging models to data, followed by optimisation [^R0089]
- A second-order polynomial with least-squares fitting approximates limit state functions when the response is nonlinear or unknown [^R0406]
- Used to approximate expensive finite element responses by polynomial regression to speed up reliability analysis [^R0406]

### Advantages
- Allows parallel computing and needs no sensitivities [^R0085]

### Limitations
- Yields an approximate rather than a global optimum [^R0085]
- Suffers from the curse of dimensionality [^R0085]
- Considerably slower than the heuristic method and allows only a limited number of design variables [^R0088]
- Difficult for complex tool geometry; earlier work parameterised tool geometry in TrueGrid and built a response surface from several simulations, which works for simple shapes only [^R0088]
- No consensus exists on which springback compensation strategy is most effective, although response surface methods are a candidate [^R0089]

### Applications
- Optimised inner gear spinning parameters with tooth fullness as the target and blank thickness and wall-thickness reduction as variables [^R0496]
- Strength coefficient, hardening exponent and initial thickness had the largest effect on severe thinning and necking in the studied model [^R0406]

# Equations
- $y = \beta_0 + \sum_i \beta_i x_i + \sum_i \beta_{ii} x_i^2 + \sum_{i<j} \beta_{ij} x_i x_j + \epsilon$ is the second-order response surface, where $y$ is the predicted response, $\beta_0$, $\beta_i$, $\beta_{ii}$, $\beta_{ij}$ are regression coefficients, $x_i$ are input variables and $\epsilon$ is the error [^R0406]

# Practical guidance
- Use response surface methods for springback compensation as a candidate strategy, recognising no consensus on the best one [^R0089]
- Prefer the heuristic method over response surfaces when many design variables are involved, since response surfaces allow only a limited number of variables and are slower [^R0088]

# Related concepts

- [sequential approximate optimization](/process_design_simulation/sequential-approximate-optimization.md)
- [tool compensation](/springback_residual/tool-compensation.md)
- [iterative compensation method](/process_design_simulation/iterative-compensation-method.md)
- [springback compensation](/springback_residual/springback-compensation.md)
- [design of experiments](/process_design_simulation/design-of-experiments.md)
- [analysis of variance](/process_design_simulation/analysis-of-variance.md)
- [reliability-based design optimization](/process_design_simulation/reliability-based-design-optimization.md)
- [monte carlo simulation](/process_design_simulation/monte-carlo-simulation.md)
- [longitudinal-tooth spinning](/process_design_simulation/longitudinal-tooth-spinning.md)

[^R0085]: Numerical Product Design: Springback Prediction, Compensation and Optimization (2008), p. 11
[^R0088]: A method for modifying the forming tool geometry in order to compensate for springback effects (2003), p. 3, 9
[^R0089]: Optimization strategies and statistical analysis for springback compensation in sheet metal forming (2015), p. 1
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 34, 35
[^R0496]: A review of process advancement of novel metal spinning (2014), p. 32
