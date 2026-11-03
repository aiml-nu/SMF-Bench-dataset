---
type: Property
title: process robustness
description: Process robustness is the insensitivity of a forming process and its part geometry to stochastic fluctuations in material and process parameters, and it must be considered before springback compensation.
tags:
- process robustness
- springback
- compensation
- regularisation
- stochastic variation
- sheet metal forming
sources:
- id: R0084
  resource: /references/R0084.md
  title: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem
- id: R0086
  resource: /references/R0086.md
  title: Improving Springback Compensation for High-Strength Steels (virtual springback compensation)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Process robustness is the insensitivity of the forming process and its resulting part geometry to stochastic fluctuations in material and process parameters. Designing for robustness means the process is made insensitive to noise variables so that springback and out-of-specification parts are controlled. Robustness is checked before compensation is applied. It can be built into compensation through a regularisation term.

# Key facts

### Dimensional deviation sources
- Dimensional deviations have a stochastic part, which includes non-systematic errors, and a deterministic part, which includes systematic errors [^R0084]
- Classical compensation acts only on the deterministic part and assumes Gaussian fluctuations [^R0084]

### Role in compensation
- A regularisation term allows process robustness targets to be built directly into the compensation minimisation [^R0084]

### Consequences of instability
- Without simulation, out-of-specification parts caused by springback cannot be fully avoided even with compensated tooling, usually because the process is unstable [^R0086]

# Equations
- $\|\boldsymbol{t}-\boldsymbol{g}_n\|_2=\Delta_{sto}+\Delta_{det}$, where $\boldsymbol{t}$ is the target geometry, $\boldsymbol{g}_n$ is the resulting geometry, $\Delta_{sto}$ is the stochastic (non-systematic) part of the dimensional deviation, and $\Delta_{det}$ is the deterministic (systematic) part [^R0084]

# Practical guidance
- Check robustness before making die design changes for springback compensation [^R0086]
- Use a regularisation term to include robustness targets in the compensation minimisation [^R0084]

# Related concepts

- [springback compensation](/springback_residual/springback-compensation.md)
- [tikhonov regularization](/process_design_simulation/tikhonov-regularization.md)
- [sigma analysis](/process_design_simulation/sigma-analysis.md)
- [springback](/springback_residual/springback.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [friction](/tribology/friction.md)

[^R0084]: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem (2021), p. 6, 8
[^R0086]: Improving Springback Compensation for High-Strength Steels (virtual springback compensation) (2008), p. 2
