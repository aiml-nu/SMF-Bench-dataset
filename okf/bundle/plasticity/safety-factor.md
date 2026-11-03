---
type: Property
title: safety factor
description: A scale factor on stress at which a failure criterion is reached; it indicates how far a stress state lies from failure, with margin of safety equal to the safety factor minus one.
tags:
- safety factor
- margin of safety
- failure index
- yield criterion
- von mises
- admissible stress
sources:
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The safety factor is the ratio of the limit stress to the admissible or equivalent stress, used to keep the equivalent stress safely below yielding. It is a scale factor on stress at which a failure criterion is reached. In COMSOL structural mechanics it is reported together with the failure index, damage index and margin of safety, which measure how close a stress state is to a failure criterion. [^R0038][^R0077]

# Key facts

### Definitions and relations
- The safety criterion requires the equivalent stress to be below the admissible stress, which equals the limit stress divided by a safety factor greater than 1. [^R0038]
- The yield criterion requires the equivalent stress to be below the limit stress. [^R0038]
- For a linear failure criterion the safety factor SF equals 1/FI; SF>1 means the criterion is fulfilled and SF<1 means it is violated. [^R0077]
- The margin of safety MoS equals SF minus 1; MoS>0 means the criterion is fulfilled and MoS<0 means it is violated. [^R0077]

### Failure index and damage index
- For a linear failure criterion the failure index FI is the ratio of the computed value to the given limit; the criterion is fulfilled when FI<1 and violated when FI>1. [^R0077]
- The damage index DI is binary: 0 when failure is not predicted and 1 when failure is predicted, based on the value of FI. [^R0077]

### Von Mises case
- For the isotropic von Mises criterion the safety factor equals the tensile (yield) strength divided by the von Mises stress. [^R0077]
- The margin of safety is computed as the safety factor minus one. [^R0077]

### Post-processing
- Safety nodes do not change the analysis results, so they can be added after a solution and evaluated by performing an Update Solution. [^R0077]

# Equations
- $\sigma_{eq} < \sigma_{am} := \frac{\sigma_L}{\upsilon_s}, \quad \upsilon_s > 1$, where $\sigma_{eq}$ is the equivalent stress, $\sigma_{am}$ the admissible stress, $\sigma_L$ the limit stress and $\upsilon_s$ the safety factor. [^R0038]
- $sf=\sigma_{ts}/\sigma_{mises}$, where $sf$ is the von Mises safety factor, $\sigma_{ts}$ the tensile strength and $\sigma_{mises}$ the von Mises stress. [^R0077]
- $ms=sf-1$, where $ms$ is the margin of safety. [^R0077]

# Practical guidance
- Use a safety factor greater than 1 so that the equivalent stress stays below the admissible stress. [^R0038]
- Safety nodes can be added after a solution without changing results; run Update Solution to evaluate them. [^R0077]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [equivalent stress](/plasticity/equivalent-stress.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [failure criterion](/formability_failure/failure-criterion.md)
- [tsai-wu failure criterion](/formability_failure/tsai-wu-failure-criterion.md)

[^R0038]: Slides on Yield Criteria (2018), p. 10
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 359, 483
