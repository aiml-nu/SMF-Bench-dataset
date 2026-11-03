---
type: Property
title: rolling force
description: Rolling force is the load with which the rolls press the strip, computed from flow stress, strip width and roll contact length.
tags:
- rolling
- roll force
- flow stress
- contact length
- plane strain
- rolling power
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Rolling force is the load the rolls exert on the strip during flat rolling. It is estimated by treating rolling as plane strain compression and scales with flow stress, friction, roll contact length and strip width. It depends on roll radius and draft through the contact length.

# Key facts

### Estimation basis
- Flat rolling load can be estimated by treating rolling as plane strain compression down to half the total thickness reduction, giving a force that rises with friction factor and contact length [^R0317]
- Using the real arc of contact length instead of the projected length increases the calculated rolling load somewhat [^R0317][^R0317]
- Rolling force per pass equals flow stress times strip width times roll contact length [^R0403]

### Flow stress
- In cold rolling the flow stress depends mainly on strain; in hot rolling it depends mainly on strain rate and temperature [^R0317]
- Flow stress increases with accumulated true strain following the strength coefficient and strain hardening exponent [^R0403]
- In the example flow stress rose from about 167 MPa to 224 MPa over four passes [^R0403]

### Roll radius and power
- Rolling force varies as the square root of roll radius, so smaller rolls require less force, which motivated 4-high mills with small work rolls [^R0403]
- Rolling force reduces with smaller roll radius, lower draft, lower flow stress (hot rolling) and lower roll speed reduces power [^R0325]

# Equations
- Plane strain estimate with projected contact length: $F = \frac{2\bar{\sigma}}{\sqrt{3}}\left(1+\frac{m l}{2(h_0+h_1)}\right) l B$, where $F$ is rolling force, $\bar{\sigma}$ mean flow stress, $m$ Tresca friction factor, $l$ projected contact length, $h_0$ and $h_1$ entry and exit thicknesses, $B$ strip width [^R0317]
- Modified with real arc length: $F = \frac{2\bar{\sigma}}{\sqrt{3}}\left(1+\frac{m\alpha_D R}{2(h_0+h_1)}\right)\alpha_D R B$, where $\alpha_D R$ is the real arc of roll contact [^R0317][^R0317]
- Roll force: $F = Y_f w L$, where $Y_f$ average flow stress, $w$ strip width, $L$ projected contact length [^R0325]
- Rolling power for two powered rolls: $P = (2\pi N) F L$, where $N$ rotational speed and $L$ torque arm [^R0325]
- Rolling force with contact length: $F = Y_f w L_c$, where $F$ force (N), $Y_f$ average flow stress (MPa), $w$ work width (mm), $L_c$ contact length (mm) [^R0403][^R0403]
- Contact length: $L_c = \sqrt{R d}$, where $R$ roll radius and $d$ draft [^R0403]
- Average flow stress in cold rolling: $Y_f = \frac{K \varepsilon^n}{1+n}$, where $K$ strength coefficient, $n$ strain hardening exponent, $\varepsilon$ true strain [^R0403]
- Flow stress power law: $Y_f = K\varepsilon^{n}$, where $K$ strength coefficient, $\varepsilon$ true strain, $n$ strain hardening exponent [^R0403]

# Practical guidance
- Smaller work rolls reduce the required rolling force, which is the motivation for 4-high mills with small work rolls [^R0403]
- Lower draft, smaller roll radius and lower roll speed reduce rolling force and power [^R0325]

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [flat rolling](/plasticity/flat-rolling.md)
- [rolling](/process_design_simulation/rolling.md)
- [slab method](/process_design_simulation/slab-method.md)
- [tresca friction](/tribology/tresca-friction.md)
- [friction in rolling](/tribology/friction-in-rolling.md)
- [draft](/process_design_simulation/draft.md)
- [rolling torque](/process_design_simulation/rolling-torque.md)
- [rolling power](/process_design_simulation/rolling-power.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 380, 381
[^R0325]: Metal forming processes (lecture slides) (), p. 57, 59
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 95, 292, 293
