---
type: Test Method
title: bending under tension test
description: A simulative friction test in which a sheet strip is drawn over a die or pin radius under back tension to reproduce die entry conditions in deep drawing.
tags:
- friction test
- tension bending
- deep drawing
- tribology
- back tension
- coefficient of friction
aliases:
- tension-bending test
sources:
- id: R0453
  resource: /references/R0453.md
  title: Coating Friction (AHSS Application Guidelines)
- id: R0460
  resource: /references/R0460.md
  title: Bending Under Tension Test with Direct Friction Measurement
- id: R0463
  resource: /references/R0463.md
  title: Contact pressure evolution and its relation to wear in sheet metal forming
- id: R0468
  resource: /references/R0468.md
  title: Environmentally benign tribo-systems for metal forming
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The tension bending test is a simulative tribology test in which a plane sheet strip is drawn over a cylindrical tool radius or pin under superimposed back tension. It reproduces the tribological conditions of the die shoulder and die entry zone in deep drawing. It is used to rank coatings, die materials and lubricants, and the friction coefficient is derived from measured tension forces.

# Key facts

### Test principle and purpose
- The test draws a plane strip over a die shoulder with back tension applied to the strip [^R0460]
- It generates the lowest strain level of the three friction tests compared in the reference [^R0453]
- It is used to evaluate tool material effects on galvanized deep drawing steel friction [^R0453]
- It is a friction test used to compare coatings and die materials [^R0453]
- Testing must be done at production temperatures: at room temperature all lubricants performed well, but at 70 C tool temperature some broke down and caused severe galling [^R0468]

### Control of parameters
- Contact pressure is varied simply by changing the back tension on the strip [^R0460]
- Unlike real deep drawing, where parameters are interrelated, normal pressure, sliding length, sliding speed and interface temperature can be varied independently in a controlled way [^R0460]

### Measurement
- In the direct transducer design, front tension, back tension and tool pin torque are measured directly, giving friction and lubricant film breakdown in a single experiment [^R0460]
- Traditionally the BUT test uses two tests, one over a fixed pin and one over a freely rotating pin, and friction is estimated from the difference in front tension [^R0473]
- Direct measurement of the central bending force in the BUT test is not possible, which can cause errors for strain-rate sensitive materials [^R0473]
- The fixed-versus-rotating roller approach removes the bending force effect so the friction coefficient can be isolated [^R0473]

### Friction behaviour (aluminium A1100)
- At low average contact pressure, surface roughening dominates so the coefficient of friction becomes constant [^R0473]
- Increasing average contact pressure flattens surface asperities, which reduces the coefficient of friction [^R0473]

### Limitations
- Bending-under-tension tests reproduce the steady-state contact pressure distribution of channel forming, but not the transient response [^R0463]

# Equations
- Coefficient of friction from drawing load, back tension, Swift bending tension and die angle: $\mu = \frac{2F_D - F_T - F_B}{\theta(F_D - F_T)}$, where $F_D$ is drawing load, $F_T$ back tension, $F_B$ Swift bending tension, $\theta$ die angle [^R0473]
- Average contact pressure: $p_{av} = \frac{F_T + F_D}{2wR}$, where $F_T$ back tension, $F_D$ drawing load, $w$ specimen width, $R$ die radius [^R0473]
- Friction coefficient for a 90 degree wrap with no bending correction: $\mu = \frac{2}{\pi}\ln\frac{F_1}{F_2}$, where $F_1$ front (pull) tension, $F_2$ back tension [^R0473]
- General capstan relation for wrap angle $\theta$ with constant friction: $\mu = \frac{1}{\theta}\ln\frac{F_1}{F_2}$, where $F_1$ pull force, $F_2$ back-tension force [^R0473]
- Friction coefficient with bending force correction: $\mu = \frac{1}{\theta}\ln\frac{F_1}{F_1+F_b}$, where $F_b$ is the bending force (Hassan et al. variant) [^R0473]

# Practical guidance
- Run the test at production temperature, since lubricants that perform well at room temperature may break down and cause galling at elevated tool temperature [^R0468]
- Vary contact pressure by changing back tension, and use the direct transducer design to measure front tension, back tension and pin torque together [^R0460]

# Related concepts

- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [coating friction](/tribology/coating-friction.md)
- [draw bead simulator test](/testing_characterisation/draw-bead-simulator-test.md)
- [die material](/tooling_equipment/die-material.md)
- [friction](/tribology/friction.md)
- [limits of lubrication](/tribology/limits-of-lubrication.md)
- [back tension](/tribology/back-tension.md)
- [die shoulder radius](/springback_residual/die-shoulder-radius.md)
- [lubricant film breakdown](/tribology/lubricant-film-breakdown.md)
- [steady-state contact pressure](/tooling_equipment/steady-state-contact-pressure.md)
- [transient contact pressure response](/tooling_equipment/transient-contact-pressure-response.md)
- [wear](/tribology/wear.md)

[^R0453]: Coating Friction (AHSS Application Guidelines) (), p. 1, 3
[^R0460]: Bending Under Tension Test with Direct Friction Measurement (2006), p. 1, 2
[^R0463]: Contact pressure evolution and its relation to wear in sheet metal forming (2008), p. 4, 5
[^R0468]: Environmentally benign tribo-systems for metal forming (2010), p. 9
[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 15, 18, 19, 24, 25
