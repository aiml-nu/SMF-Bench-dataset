---
type: Operation
title: mass scaling
description: Mass scaling is a numerical speed-up technique in explicit finite element sheet forming that artificially increases material density to enlarge the stable time increment and reduce CPU time.
tags:
- mass scaling
- explicit fe
- time step
- sheet forming
- cpu time
- density
sources:
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
- id: R0155
  resource: /references/R0155.md
  title: Virtual Die Tryout of Miniature Stamping Parts
- id: R0387
  resource: /references/R0387.md
  title: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Mass scaling is a numerical speed-up technique for explicit finite element simulation of sheet metal forming. It artificially increases the material density of the blank, typically of small elements, so the stable time increment becomes larger. The total CPU time is reduced, at the cost of some dynamic accuracy. [^R0155][^R0387][^R0147]

# Key facts

### Effect on time step and cost
- Increasing the material density in the explicit simulation enlarges the time step and lowers total CPU time. [^R0155]
- Mass scaling increases the maximum stable time increment by artificially increasing density, reducing simulation time by the square root of the scaling factor. [^R0387]
- Small elements would otherwise force a short explicit time step; mass scaling is used to avoid this. [^R0147]
- In the miniature retainer study, scaling blank density by 100 times reduced CPU time to about one-tenth of normal execution, while thickness results still matched real tryout. [^R0155]

### Errors and limitations
- Mass scaling introduces errors in high-frequency effects; the authors judged these unimportant for sheet metal forming problems. [^R0155]
- Without monitoring, mass scaling can corrupt the solution. [^R0147]
- Load rate scaling, by comparison, gives a linear speed-up, but excessive scaling factors introduce inertial effects that distort the mechanical response. [^R0387]

# Equations
- $\delta t = \frac{L_e}{c_d}$, the Courant-type stable time increment, where $\delta t$ is the stable time step, $L_e$ is the smallest element characteristic length, and $c_d$ is the dilatational wave speed. [^R0387]
- $c_d=\sqrt{\frac{E}{\rho}}$, where $E$ is Young's modulus and $\rho$ is material density. Mass scaling raises $\rho$, which increases $\delta t$. The square-root terms are reconstructed from a garbled source. [^R0387]

# Practical guidance
- Restore the scaled density to its true value before a normal production run; the authors warn engineers to undo the scaling before the final run. [^R0155]
- Monitor the solution when using mass scaling, since it can corrupt results if not checked. [^R0147]
- Keep scaling factors moderate, since excessive scaling introduces inertial effects. [^R0387]

# Related concepts

- [explicit time integration](/process_design_simulation/explicit-time-integration.md)
- [explicit finite element method](/process_design_simulation/explicit-finite-element-method.md)
- [time step](/process_design_simulation/time-step.md)
- [velocity scaling](/process_design_simulation/velocity-scaling.md)
- [sub-cycling](/process_design_simulation/sub-cycling.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [explicit finite element analysis](/process_design_simulation/explicit-finite-element-analysis.md)

[^R0147]: Topology Optimization of a Stamping Die (2006), p. 35, 45
[^R0155]: Virtual Die Tryout of Miniature Stamping Parts (2003), p. 4, 7
[^R0387]: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method (2015), p. 4, 5
