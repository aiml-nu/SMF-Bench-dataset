---
type: Model
title: elastic perfectly plastic material
description: An idealised material with linear elastic response up to a constant flow stress S, used to derive closed-form bending moments, residual stresses and springback.
tags:
- sheet metal
- bending
- elastic perfectly plastic
- springback
- flow stress
- bauschinger effect
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
An elastic perfectly plastic material responds linearly elastically up to a constant flow stress S and then deforms plastically at that stress without hardening. It is an idealisation used to derive closed-form bending moments and springback in sheet bending. The notes apply it to plane strain bending of a sheet of thickness t.

# Key facts

### Transition and moments
- The elastic-to-plastic transition in bending occurs at distance y_e = m t/2, with m = (1/rho_e)/(1/rho), so y_e varies between 0 and t/2. [^R0412]
- The elastic limit moment is M_e = S t^2/6 and the fully plastic moment is M_p = S t^2/4, giving M_p/M_e = 3/2. [^R0412]

### Unloading and reverse yielding
- Without the Bauschinger effect, reversing the stress requires a stress change of 2S before yielding in reverse. [^R0412]
- Unloading from the fully plastic state is elastic when the stress change is 3S/2. [^R0412]
- Reverse bending yields at a moment of half the initial elastic moment, M_e/2, when the Bauschinger effect is neglected. [^R0412]

### Residual stress
- After unloading from the fully plastic moment, the residual stress is compressive at the tension-side surface and tensile at the compression-side surface, with magnitude S/2 at the surface. [^R0412]

# Equations
- Change in curvature on unloading from the fully plastic state: $\frac{\delta(1/\rho)}{}=-\frac{3S}{E't}$, where S is the plane strain flow stress, E' is the plane strain modulus and t is the thickness. [^R0412]
- Springback in angle for elastic perfectly plastic bending unloaded from full plasticity: $\frac{\delta\theta}{\theta}=-\frac{3S}{E'}\frac{\rho_0}{t}$, where $\rho_0$ is the reference die radius. This simple model ignores strain hardening and strain rate. [^R0412]
- Elastic limit moment and fully plastic moment per unit width: $M_e=\frac{S t^2}{6}$, $M_p=\frac{S t^2}{4}$, where S is the plane strain flow stress and t the sheet thickness. [^R0412]
- Transition distance: $y_e = m t/2$, with $m=(1/\rho_e)/(1/\rho)$, where $\rho_e$ is the radius at the elastic limit and $\rho$ the current radius. [^R0412]

# Related concepts

- [springback](/springback_residual/springback.md)
- [yield strength](/plasticity/yield-strength.md)
- [elastic modulus](/plasticity/elastic-modulus.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [plane strain flow stress](/plasticity/plane-strain-flow-stress.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 208, 210, 211, 212, 213, 214, 215, 216
