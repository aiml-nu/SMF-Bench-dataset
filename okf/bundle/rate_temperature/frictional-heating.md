---
type: Phenomenon
title: frictional heating
description: Temperature rise at a sliding interface caused by friction energy dissipated in a thin surface layer of the workpiece, which in turn raises adhesion and promotes galling.
tags:
- friction
- heat generation
- galling
- adhesion
- sheet metal
- temperature
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0465
  resource: /references/R0465.md
  title: 'Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Frictional heating is the temperature rise produced when energy dissipated by interface friction during sliding heats a thin surface layer of the workpiece. The rise depends on friction factor, flow stress, contact area, sliding time and heated layer volume. Higher temperature at the sliding interface increases adhesion and so promotes galling.

# Key facts

### Energy and temperature rise
- Friction energy equals the shear force times the sliding length, with shear stress taken as m times flow stress over root 3 (Tresca form). [^R0317]
- Friction-induced temperature rise is proportional to friction factor, flow stress, contact area and sliding time, and inversely proportional to the heated layer volume. [^R0317]
- Increasing normal load from 100 to 300 N raised the estimated maximum sheet surface temperature from about 75 C to 135 C (about 80% increase), with friction coefficient 0.3 and initial temperature 20 C. [^R0465]

### Adhesion and galling
- Adhesion between steel surfaces increases as temperature rises, starting around 100 C for a low-alloyed carbon steel. [^R0465]
- The performance loss with rising load may be attributed to this temperature effect. [^R0465]

# Equations
- Friction temperature rise: $T_F = \frac{m\bar{\sigma} A v t}{\sqrt{3}\, c\, V_a \rho}$, where $m$ is the friction factor, $\bar{\sigma}$ the flow stress, $A$ the contact area, $v$ the sliding velocity, $t$ the time, $V_a$ the heated surface layer volume, $c$ the heat capacity and $\rho$ the density. [^R0317]
- Maximum sheet surface temperature rise for a rectangular heat source: $\theta_{max}^s=0.64\frac{\mu p_a b}{k_s+k_t}\left[\sinh^{-1}\frac{a}{b}+\frac{a}{b}\sinh^{-1}\frac{b}{a}\right]$, where $\mu$ is the friction coefficient, $p_a$ the contact pressure, $a$ and $b$ the half-lengths of the contact, and $k_s$ and $k_t$ the thermal conductivities of sheet and tool. [^R0465]
- Peclet number distinguishing low and high speed heating: $\mathrm{Pe}=\frac{vb}{\kappa}=\frac{v b \rho c_p}{k}$, where $v$ is the sliding velocity, $\kappa$ the thermal diffusivity, $\rho$ the density, $c_p$ the specific heat and $k$ the conductivity. [^R0465]

# Practical guidance
- Higher normal load raises interface temperature and therefore adhesion, so load increases can degrade performance through this temperature effect. [^R0465]

# Related concepts

- [friction factor](/tribology/friction-factor.md)
- [adhesive wear](/tribology/adhesive-wear.md)
- [galling](/tribology/galling.md)
- [contact pressure](/tribology/contact-pressure.md)
- [lubricant](/tribology/lubricant.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 174
[^R0465]: Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets (2009), p. 7
