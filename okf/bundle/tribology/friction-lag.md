---
type: Phenomenon
title: friction lag
description: Lag of friction force behind changes in sliding velocity, also called frictional memory, causing dynamic friction to loop around the steady-state curve.
tags: []
sources:
- id: R0028
  resource: /references/R0028.md
  title: 'Characterization and Modeling of Friction and Wear: An Overview'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Lag of friction force behind changes in sliding velocity, also called frictional memory, causing dynamic friction to loop around the steady-state curve.

# Key facts

- In lubricated friction the lag arises from the time needed to change lubricant film thickness (squeeze effect).[^R0028]
- In dry sliding the lag arises because local adhesion increases with contact time of opposing asperities due to normal creep.[^R0028]
- Friction force is higher during acceleration than deceleration, so the dynamic friction curve circles the steady-state Stribeck curve.[^R0028]

# Equations

- $\frac{dF}{dt}=\frac{1}{\sigma_0}\left(\alpha\,s(v)-F\right)$ — Friction lag model: friction force F relaxes toward steady-state Stribeck value s(v) with time constant set by a lag parameter; F(0)=0 (symbols reconstructed from garbled source, lag-model form)[^R0028]

# Related concepts

- [stribeck curve](/tribology/stribeck-curve.md)
- [pre-sliding regime](/tribology/pre-sliding-regime.md)

[^R0028]: Characterization and Modeling of Friction and Wear: An Overview (2011), p. 3, 4
