---
type: Defect
title: fretting wear
description: Fretting wear is surface damage from small-amplitude cyclic slip between contacting surfaces, producing debris and fatigue-related damage.
tags:
- fretting wear
- contact mechanics
- cyclic slip
- surface damage
- fatigue
- wear
sources:
- id: R0021
  resource: /references/R0021.md
  title: Slip and wear at a corner with Coulomb friction and an interfacial strength
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Fretting wear is wear induced by cyclic or small-amplitude oscillatory slip between contacting surfaces, often limiting the life of engineering components. It is described as a mixture of adhesive, abrasive and fatigue wear that produces debris. Damage typically initiates at contact corners where elastic analyses predict high, singular stresses.

# Key facts

### Initiation and life limitation
- Fretting wear induced by cyclic slip between two contacting surfaces can limit the life of many engineering components [^R0021]
- Wear is initiated at contact corners where elastic analyses predict high, singular stresses [^R0021]

### Motion regimes
- Reciprocal motion is classified as partial or gross sliding depending on whether amplitude is smaller or larger than the initial apparent contact size in the sliding direction [^R0023]
- Transitions between partial and gross slip regimes alter contact stiffness and energy dissipation, which are key factors in noise generation during fretting [^R0023]

### Signatures and damage mechanisms
- Fretting wear involves small-amplitude oscillatory motion and generates distinct vibrational signatures that manifest as noise [^R0023]
- Studies on aluminum alloys show a transition from abrasive wear at low oscillation frequency to adhesive wear at high frequency, with protective oxide layers forming at high temperature and frequency [^R0023]

# Equations
- Miner-rule cumulative fatigue damage at fretting cycle $m$: $D_m(x) = \sum_{i=1}^{m} \frac{\Delta N}{N_{f,i}(x)}$, where $D_m(x)$ is the cumulative damage at point $x$, $\Delta N$ is the jump factor, and $N_{f,i}(x)$ is the fatigue life at point $x$ from a multiaxial criterion [^R0023]

# Practical guidance
- No explicit recommendations are given in the notes.

# Related concepts

- [partial slip](/tribology/partial-slip.md)
- [wear scar](/quality_defects/wear-scar.md)
- [archard wear law](/tribology/archard-wear-law.md)
- [third body](/tribology/third-body.md)
- [adhesive wear](/tribology/adhesive-wear.md)
- [abrasive wear](/tribology/abrasive-wear.md)
- [fatigue wear](/tribology/fatigue-wear.md)

[^R0021]: Slip and wear at a corner with Coulomb friction and an interfacial strength (2015), p. 1
[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 6, 7, 15, 16
