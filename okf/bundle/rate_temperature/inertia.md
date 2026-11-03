---
type: Phenomenon
title: inertia
description: Inertia is the tendency of material points to resist changes in velocity, which becomes dominant in high-velocity forming and stabilises plastic flow against localization and wrinkling.
tags:
- inertia
- high-velocity forming
- necking
- wrinkling
- strain rate
- formability
sources:
- id: R0338
  resource: /references/R0338.md
  title: An analysis of microstructural and thermal softening effects in dynamic necking inception
- id: R0428
  resource: /references/R0428.md
  title: High-Velocity Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Inertia is the resistance of material points to changes in their velocity. In conventional forming its effects can be ignored, but in high-velocity forming inertial forces dominate and alter formability and wrinkling behaviour. At high strain rates, material inertia stabilises plastic flow by delaying flow localization and necking.

# Key facts

### Basic behaviour
- A body prefers to maintain its launch velocity, and the force needed to change its velocity is inversely proportional to the time available for the change [^R0428]
- Inertial forces can be ignored in conventional forming but are dominant in high-velocity forming, where they change formability and wrinkling behaviour [^R0428]

### Effects on wrinkling and necking
- Inertia strongly suppresses wrinkling in ring compression and in tube and sheet flanging when the part is launched uniformly [^R0428]
- Increasing loading rate decreases the critical perturbation growth, because strain rate enhances the stabilising role of inertia and delays localization [^R0338]
- Dynamic necking at high strain rate is dominated by inertia, consistent with predictions for expanding rings [^R0338]

# Equations
- Newton's second law relating force to inertia: $\vec{F}=m\vec{a}$, where $\vec{F}$ is force, $m$ is mass and $\vec{a}$ is acceleration [^R0428]

# Practical guidance
- Consider inertial effects when forming at high velocity, since they change formability and wrinkling compared with conventional forming [^R0428]

# Related concepts

- [dynamic necking](/formability_failure/dynamic-necking.md)
- [necking strain](/formability_failure/necking-strain.md)
- [high-velocity forming](/process_design_simulation/high-velocity-forming.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [formability](/formability_failure/formability.md)

[^R0338]: An analysis of microstructural and thermal softening effects in dynamic necking inception (2015), p. 1, 19, 20, 30
[^R0428]: High-Velocity Metal Forming (2006), p. 2, 4
