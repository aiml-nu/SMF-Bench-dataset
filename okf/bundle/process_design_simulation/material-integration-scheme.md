---
type: Operation
title: material integration scheme
description: Numerical update of stress from strain increments in finite element analysis using explicit, implicit and semi-implicit integration schemes for viscoplastic and elastoplastic materials.
tags:
- integration scheme
- viscoplasticity
- elastoplasticity
- finite element
- stress update
- norton-hoff
sources:
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A material integration scheme is a numerical procedure that updates stress from strain increments within a finite element analysis. Explicit, implicit and semi-implicit variants evaluate the rate-dependent terms at the start, end or averaged over the time increment. For elastoplastic materials the scheme must also enforce the yield criterion at the end of the increment.

# Key facts

### Viscoplastic schemes
- For an elastic viscoplastic material with Norton-Hoff law and no strain hardening, the explicit scheme updates stress using the stress and viscoplastic strain rate at the beginning of the increment [^R0552]
- The implicit scheme evaluates the elastic strain rate and viscoplastic strain rate at the end of the time increment, while the semi-implicit scheme averages the start and end values [^R0552]

### Elastoplastic schemes
- Integration schemes for elastoplasticity must respect the yield criterion: once yield is reached the plastic multiplier is chosen so the stress satisfies the yield function at the end of the increment [^R0552]
- Without enforcing the yield constraint, the elastoplastic update generally violates the yield criterion at the end of the increment [^R0552]
- If a transition from elastic to elastoplastic deformation occurs within one increment, the increment is split into an elastic subincrement and an elastoplastic subincrement, each integrated separately [^R0552]

# Equations
- Norton-Hoff viscoplastic strain-rate tensor: $\dot{\varepsilon}^p = \frac{1}{2K}\left(\frac{\bar{\sigma}}{\sqrt{3}K}\right)^{\frac{1}{m-1}} s$ where $\dot{\varepsilon}^p$ is the viscoplastic strain-rate tensor, $K$ is the consistency, $m$ is the rate sensitivity index, $s$ is the deviatoric stress and $\bar{\sigma}$ is the equivalent stress [^R0552]
- Explicit scheme for elastic viscoplasticity: $\sigma(t+\Delta t)=\sigma(t)+\left[\lambda^e\dot{\theta}^e(t)\mathbf{1}+2\mu^e\left(\dot{\varepsilon}(t)-\frac{1}{2K}\left(\frac{\bar{\sigma}(t)}{\sqrt{3}K}\right)^{\frac{1}{m-1}}s(t)\right)\right]\Delta t$ where $\lambda^e$ and $\mu^e$ are the Lame coefficients, $\theta$ is the volumetric strain and $\Delta t$ is the time increment [^R0552]

# Practical guidance
- Split an increment that contains an elastic-to-elastoplastic transition into an elastic subincrement and an elastoplastic subincrement and integrate each separately [^R0552]

# Related concepts

- [viscoplasticity](/rate_temperature/viscoplasticity.md)
- [elastoplasticity](/plasticity/elastoplasticity.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [plastic multiplier](/plasticity/plastic-multiplier.md)
- [norton-hoff law](/hardening_microstructure/norton-hoff-law.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 25, 26
