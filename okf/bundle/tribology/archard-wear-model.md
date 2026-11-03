---
type: Model
title: archard wear model
description: Classical wear model relating wear volume to normal load, sliding distance and surface hardness via an experimentally determined wear coefficient.
tags:
- wear
- archard model
- tribology
- friction
- sheet metal forming
- fe simulation
aliases:
- Archard wear model
sources:
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
- id: R0140
  resource: /references/R0140.md
  title: Analysis of the risk of galling in sheet metal stamping dies with drawbeads
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Archard wear model is a classical wear model that links wear volume to normal load and sliding distance through an experimentally determined wear coefficient. It is driven by frictional energy dissipation [^R0023]. In its common form, wear volume is also inversely proportional to surface hardness [^R0140].

# Key facts

### Scope and use
- The model is the most commonly applied wear model in commercial FE software for manufacturing processes [^R0140].
- It has been pivotal for wear prediction and was later extended by more complex models that include material, environmental and mechanical factors [^R0023].

### Strengths and limitations
- It performs well for adhesive wear in metals [^R0023].
- It struggles with composites and polymers [^R0023].
- Accuracy diminishes outside the tested scenarios because the wear coefficient is determined experimentally [^R0023].
- It neglects contact geometry and third-body effects [^R0023].
- Refined formulations exist, such as fretting wear models where wear rate is inversely proportional to wear scar width [^R0023].

### Wear coefficient
- The wear coefficient is set by the contact pair materials [^R0140].

# Equations
- Wear volume: $w = \frac{K F_N L}{H}$ [^R0140], where $w$ is wear volume (mm^3), $K$ is the wear coefficient, $F_N$ is normal force (N), $L$ is accumulated sliding length (mm), and $H$ is surface hardness (HRC).
- Wear volume rate per unit area: $\dot{w} = \frac{K P v_t}{H}$ [^R0140], where $P$ is normal pressure (MPa), $v_t$ is relative sliding velocity, and $H$ is hardness.

# Practical guidance
- Use the model with caution for composites and polymers, and for conditions outside those where the wear coefficient was determined [^R0023].
- Consider refined formulations when contact geometry or third-body effects are significant [^R0023].

# Related concepts

- [adhesive wear](/tribology/adhesive-wear.md)
- [abrasive wear](/tribology/abrasive-wear.md)
- [wear coefficient](/tribology/wear-coefficient.md)
- [friction-induced noise](/tribology/friction-induced-noise.md)
- [wear rate](/tribology/wear-rate.md)
- [third body](/tribology/third-body.md)
- [wear work](/tribology/wear-work.md)
- [tribosystem](/tribology/tribosystem.md)

[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 12, 13, 26, 27, 28
[^R0140]: Analysis of the risk of galling in sheet metal stamping dies with drawbeads (2020), p. 3
