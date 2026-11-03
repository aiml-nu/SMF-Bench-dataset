---
type: Property
title: forging force
description: Axial force required to upset or forge a workpiece, set by flow stress, contact area and friction, and used to size equipment and energy.
tags:
- forging
- forging force
- flow stress
- friction
- upsetting
- metal forming
sources:
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Forging force is the axial load needed to upset or forge a workpiece. It determines the size of equipment and the energy required, and it depends on flow stress and friction [^R0485]. It is commonly estimated as flow stress times a shape factor times contact area [^R0403]. For flat-die upsetting, a Taylor-series approximation of the radial integral gives a friction multiplier on the projected area [^R0485].

# Key facts

### Dependence on deformation and friction
- Stress and strain determine the deformation force, and that force dictates equipment and energy requirements [^R0485].
- Friction raises the forging pressure needed: sticking friction at high coefficient of friction requires higher forces than sliding at low friction [^R0403].

### Flow stress basis
- In cold forging the flow stress is taken as a strength-coefficient power law of strain; in hot forging it is taken as yield strength [^R0403].

### Model assumptions and validity
- In an axisymmetric upsetting analysis, the assumptions include Tresca yield, plastic flow, a constant friction coefficient and no barreling [^R0485].
- The Taylor-series friction approximation is valid for small 2μR/h, where μ is friction coefficient, R is die contact radius and h is instantaneous height [^R0485].

### Worked example
- With yield strength Y = 75000 psi and h = 1/2 inch, the forging force rises with part size and increases with friction coefficient; at a part size of 0.25 inch it reaches roughly 7 to 8.5 tons depending on friction [^R0485].

# Equations
- Forging force (general form): $F_{forge} = K_f Y_f A$, where $K_f$ is the shape factor, $Y_f$ the flow stress (MPa) and $A$ the cross-sectional area (mm²) [^R0403].
- Forging shape factor: $K_f = 1 + 0.4\frac{\mu D}{h}$, where $\mu$ is the friction coefficient, $D$ the contact dimension and $h$ the work height [^R0403].
- Cold-forging flow stress: $Y_f = K\varepsilon^n$, where $K$ is the strength coefficient (MPa), $\varepsilon$ the strain and $n$ the strain-hardening exponent [^R0403].
- Flat-die upsetting force: $|F_z| = (\pi R^2)\cdot Y\cdot\left(1+\frac{2\mu R}{3h}\right)$, where $R$ is contact radius, $Y$ flow stress, $\mu$ Coulomb friction coefficient and $h$ current height; the bracket is the friction multiplier [^R0485].

# Practical guidance
- Use the Taylor-series friction multiplier only when 2μR/h is small, since it is an approximation valid in that range [^R0485].

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [friction](/tribology/friction.md)
- [forging shape factor](/plasticity/forging-shape-factor.md)
- [friction in forging](/tribology/friction-in-forging.md)
- [plastic deformation](/plasticity/plastic-deformation.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [contact pressure](/tribology/contact-pressure.md)
- [upsetting](/process_design_simulation/upsetting.md)

[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 116, 117, 119
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 8, 10, 13, 15
