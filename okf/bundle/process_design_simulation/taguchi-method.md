---
type: Operation
title: taguchi method
description: Taguchi method is a design-of-experiments approach using orthogonal arrays and signal-to-noise ratios to find optimal process parameter levels with few runs.
tags:
- taguchi method
- design of experiments
- orthogonal array
- signal-to-noise ratio
- springback
- anova
sources:
- id: R0359
  resource: /references/R0359.md
  title: 'Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method'
- id: R0393
  resource: /references/R0393.md
  title: 'Factors Affecting on Springback in Sheet Metal Bending: A Review'
- id: R0395
  resource: /references/R0395.md
  title: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Taguchi method is a statistical design-of-experiments approach that uses orthogonal arrays and signal-to-noise ratios to identify optimal parameter levels with few runs. In sheet metal forming studies it has been combined with FEM and ANOVA to rank process parameters and optimise springback and spring-go. It reduces the number of required experiments or simulations compared with full-factorial designs.

# Key facts

### Run reduction
- An L9 orthogonal array with three levels for each of four factors reduces the required runs from 81 full-factorial experiments to 9. [^R0359]
- An L9 orthogonal array (3 factors at 3 levels) was used to reduce the 27 full combinations to 9 simulations. [^R0395]

### Response criteria
- In the Taguchi approach a smaller FLD value corresponds to better formability. [^R0359]
- For minimizing springback angle the smaller-is-better signal-to-noise ratio was used. [^R0395]

### Applications and results
- Combining FEM, the Taguchi technique and ANOVA allows the degree of importance of process parameters in V-bending to be predicted and optimised for springback and spring-go. [^R0393]
- The optimum levels found for minimizing springback angle were width 20 mm, thickness 2 mm and radius 3.5 mm. [^R0395]

# Equations
- $S/N = -10\log_{10}\left[\frac{1}{n}\sum_{i=1}^{n} y_i^2\right]$, the smaller-is-better signal-to-noise ratio [^R0395], where $n$ is the number of repetitions and $y_i$ is the simulated springback result for run $i$.

# Practical guidance
- Use an L9 orthogonal array for three factors at three levels to reduce 27 full combinations to 9 simulations. [^R0395]

# Related concepts

- [springback](/springback_residual/springback.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [analysis of variance](/process_design_simulation/analysis-of-variance.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [spring-go](/springback_residual/spring-go.md)
- [sensitivity analysis](/process_design_simulation/sensitivity-analysis.md)

[^R0359]: Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method (2023), p. 6
[^R0393]: Factors Affecting on Springback in Sheet Metal Bending: A Review (2014), p. 3
[^R0395]: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation (2016), p. 2, 3
