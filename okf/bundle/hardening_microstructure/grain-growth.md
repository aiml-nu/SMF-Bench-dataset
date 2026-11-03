---
type: Phenomenon
title: grain growth
description: Enlargement of grains in metals, driven by reduction of grain boundary surface energy, occurring after recrystallization or during heating, hot working residual heat, or superplastic deformation.
tags:
- grain growth
- recrystallization
- annealing
- grain boundary energy
- abnormal grain growth
- superplasticity
sources:
- id: R0031
  resource: /references/R0031.md
  title: 'Manufacturing Science-I, Unit-3: Metal Forming Process'
- id: R0112
  resource: /references/R0112.md
  title: Introduction (Chapter 1)
- id: R0319
  resource: /references/R0319.md
  title: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0419
  resource: /references/R0419.md
  title: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy
- id: R0439
  resource: /references/R0439.md
  title: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Grain growth is the coarsening of grains, in which the average grain size increases when metal is heated beyond completion of recrystallization, driven by grain boundary surface energy [^R0112][^R0403]. It is the final annealing stage that follows recrystallization [^R0319]. The term is also used for grain enlargement from residual heat after hot working and for grain coarsening during superplastic deformation and austenitisation [^R0031][^R0419][^R0439].

# Key facts

### Mechanism and types
- Normal grain growth eliminates smaller grains and lets larger grains grow, lowering grain boundary energy [^R0112].
- Abnormal grain growth (secondary recrystallization) is the selective growth of a few large grains and can occur when normal grain growth is inhibited [^R0112].
- Grain growth reduces grain boundary area and is driven by the high surface energy of small grains [^R0403].
- Grain boundary migration, not grain rotation and coalescence, was established as the mechanism of grain growth [^R0112].

### Conditions and effects
- Extra heat left in the material after hot working promotes grain growth, leading to poor mechanical properties [^R0031].
- In Ti-6Al-4V at 927 C, grain growth occurring simultaneously with deformation explains nearly all of the observed hardening [^R0419].
- An initial grain size of 6.4 micrometres grew to about 7.6, 8.4 and 8.9 micrometres after straining to true strains of 0.3, 0.6 and 1.0 at 1e-4/s, which exceeds growth in the absence of deformation [^R0419].
- Grain growth is enhanced by imposed strain rate; at slower strain rates the longer exposure time gives larger absolute grain size at the same strain [^R0419].
- Growth during superplastic deformation increases flow stress and causes apparent strain hardening [^R0419].
- Austenite grain growth during austenitisation depends on temperature and time [^R0439].

# Equations
- Power law relating grain diameter to time, with $D_o$ the pre-annealing average grain diameter, $D_t$ the grain diameter after time $t$, $k$ a constant and $n$ the grain-growth exponent: $D_t - D_o = k\,t^n$ [^R0403].
- Grain size after time $t$ (minutes): $d = d_0\left(\frac{t}{10}\right)^{n}$, where $d$ is grain size in micrometres, $d_0$ the initial grain size in micrometres, and $n$ a growth exponent that increases with strain rate [^R0419].
- Growth exponent for Ti-6Al-4V at 927 C: $n = 1.8\,(\dot{\varepsilon} + 0.00005)^{0.257}$, where $\dot{\varepsilon}$ is strain rate in s$^{-1}$ [^R0419].

# Practical guidance
- Limit residual heat after hot working, since it promotes grain growth and degrades mechanical properties [^R0031].

# Related concepts

- [hot working](/hardening_microstructure/hot-working.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)
- [driving pressure](/hardening_microstructure/driving-pressure.md)
- [abnormal grain growth](/hardening_microstructure/abnormal-grain-growth.md)
- [annealing](/hardening_microstructure/annealing.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [recrystallization annealing](/hardening_microstructure/recrystallization-annealing.md)
- [grain growth hardening](/hardening_microstructure/grain-growth-hardening.md)
- [superplasticity](/rate_temperature/superplasticity.md)
- [flow stress](/plasticity/flow-stress.md)
- [phase transformation](/hardening_microstructure/phase-transformation.md)
- [hot stamping](/hardening_microstructure/hot-stamping.md)

[^R0031]: Manufacturing Science-I, Unit-3: Metal Forming Process (2020), p. 3
[^R0112]: Introduction (Chapter 1) (2004), p. 3, 5, 6
[^R0319]: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1 (2010), p. 6
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 77, 78
[^R0419]: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy (1979), p. 1, 4, 5, 8
[^R0439]: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College (2021), p. 6
