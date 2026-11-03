---
type: Equation
title: reynolds equation
description: Governing lubrication equation relating pressure gradient to film thickness and surface velocities in a thin lubricant film.
tags:
- lubrication
- reynolds equation
- hydrodynamic pressure
- thin film
- mixed lubrication
- friction
aliases:
- Reynolds equation
sources:
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Reynolds equation is the governing differential equation for hydrodynamic pressure in a thin lubricant film. It is derived from Navier-Stokes and continuity under thin-film, laminar, Newtonian and smooth-surface assumptions [^R0470][^R0456]. It links film thickness and pressure gradient for incompressible isoviscous lubricant in steady two-dimensional flow [^R0456]. In mixed lubrication models it is used to compute pressure in the gap between slider and workpiece, with p=0 at inlet and outlet [^R0459].

# Key facts

### Assumptions
- Derivation assumes laminar flow, film thickness thin relative to the contact zone, Newtonian lubricant, zero slip at walls and smooth surfaces [^R0470].
- Valid for incompressible isoviscous liquids with steady two-dimensional flow [^R0456].

### Behaviour of the solution
- Pressure is maximum where gap height equals h0; the flow there is pure Couette with net flow per unit width of h0 V over 2 [^R0459].
- Applying the Reynolds equation to the overall slider geometry predicted effects that were too small; including material roughness gave better agreement [^R0459].

### Rough surfaces
- In the averaged form for rough surfaces, flow factors Phi_p (pressure flow) and Phi_s (shear flow) modify the standard equation; for smooth surfaces Phi_p equals identity and Phi_s equals zero [^R0470].

# Equations
- Reynolds equation for thick film: $\frac{h^3}{12\mu}\frac{dp}{dx}=\frac{(U+V)h}{2}+C_1$, where $h$ is film thickness, $\mu$ lubricant viscosity, $p$ pressure, $x$ position along the film, $U$ and $V$ workpiece and tooling surface velocities, $C_1$ an integration constant [^R0456].
- Friction shear stress from film shear: $\tau_f=\mu\frac{(U-V)}{h}$, where $\tau_f$ is friction stress and $U-V$ the relative surface velocity [^R0456].
- Pressure gradient in gap: $\frac{\partial p}{\partial x}=\frac{6\eta V}{h^{3}}\left(h-h_{0}\right)$, where $\eta$ is viscosity, $V$ sliding speed, $h$ gap height and $h_0$ a constant set by the pressure maximum [^R0459][^R0459].
- Thin-film pressure form (given for context, not stated verbatim in the source): $\frac{\partial}{\partial x}\left(h^{3}\frac{\partial p}{\partial x}\right)+\frac{\partial}{\partial y}\left(h^{3}\frac{\partial p}{\partial y}\right)=6\eta U\frac{\partial h}{\partial x}$, with local gap $h$, viscosity $\eta$ and sliding speed $U$ [^R0459].
- Averaged Reynolds equation for rough surfaces: $\nabla\cdot\left(\frac{h^3}{12\eta}\Phi_p\nabla p_{lub}\right)=\nabla\cdot\left(\frac{h(v_1+v_2)}{2}+\frac{S_q}{2}(v_1-v_2)\Phi_s\right)+\frac{\partial h}{\partial t}$, where $p_{lub}$ is hydrodynamic pressure, $h$ film thickness, $\eta$ dynamic viscosity, $\Phi_p$ and $\Phi_s$ pressure and shear flow factors, $S_q$ composite RMS roughness, and $v_1$, $v_2$ lower and upper surface velocities [^R0470].

# Related concepts

- [mixed lubrication](/tribology/mixed-lubrication.md)
- [lubrication regime](/tribology/lubrication-regime.md)
- [lubricant viscosity](/tribology/lubricant-viscosity.md)
- [friction](/tribology/friction.md)
- [stribeck curve](/tribology/stribeck-curve.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [averaged reynolds equation](/tribology/averaged-reynolds-equation.md)
- [flow factor](/tribology/flow-factor.md)
- [fluid film thickness](/tribology/fluid-film-thickness.md)

[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 158
[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 101, 102, 103, 143
[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 2, 4, 5
