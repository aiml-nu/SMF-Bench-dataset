---
type: Property
title: compensation factor
description: A scalar multiplier applied to springback displacement in compensation, whose required value depends on material, geometry and process.
tags:
- springback
- compensation
- tool-correction
- one-step-compensation
- stretch-bending
- process-parameter
sources:
- id: R0083
  resource: /references/R0083.md
  title: 'Springback Compensation: Fundamental Topics and Practical Application'
- id: R0091
  resource: /references/R0091.md
  title: The development of a finite elements based springback compensation tool for sheet metal products
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The compensation factor is a scalar multiplier applied to the springback displacement when compensating tool geometry. In one-step compensation it scales the springback displacement, and in iterative displacement adjustment it sets how strongly the tool is moved for each deviation. Its required value depends on material, geometry and process [^R0083][^R0091].

# Key facts

### Range and sufficiency
- For real products the one-step compensation factor can lie between 0.7 and 2.5 and can only be estimated beforehand [^R0083].
- In the displacement adjustment update the factor is generally negative and varies between -2.5 and -1.0 [^R0091].
- A compensation factor of 1.0 is sufficient only if springback does not change after compensating the tools [^R0083].

### Dependencies
- In the stretch-bending model the optimal compensation factor rises with increasing tension until the whole bar deforms plastically, then drops to 1.0 [^R0083].
- The optimal compensation factor increases with material strength, being higher for higher strength steels [^R0083].
- Increasing bending deformation (smaller desired radius) decreases the optimal compensation factor [^R0083].

### Verification
- A factor of -1.0 applied to the reference mesh is used to check whether the control surface can model the springback shape [^R0091].

# Equations
- $a_{opt}=u_{comp}/u_{sb}$, where $a_{opt}$ is the optimal compensation factor, $u_{comp}$ is the compensation displacement at the bar end, and $u_{sb}$ is the springback displacement [^R0083].
- $a_{local}=u_{comp,5}/u_{sb}$, where $a_{local}$ is the local compensation factor at a node, $u_{comp,5}$ is the compensation displacement in iteration 5, and $u_{sb}$ is the original springback displacement [^R0083].

# Related concepts

- [displacement adjustment method](/springback_residual/displacement-adjustment-method.md)
- [springback compensation](/springback_residual/springback-compensation.md)
- [springback](/springback_residual/springback.md)
- [stretch-bending model](/springback_residual/stretch-bending-model.md)

[^R0083]: Springback Compensation: Fundamental Topics and Practical Application (2006), p. 2, 4
[^R0091]: The development of a finite elements based springback compensation tool for sheet metal products (2005), p. 3, 10
