---
type: Model
title: strain gradient plasticity
description: Continuum plasticity framework in which geometrically necessary dislocations from plastic strain gradients add flow resistance and introduce a material length scale that explains smaller-is-stronger size effects.
tags:
- plasticity
- size effect
- geometrically necessary dislocations
- length scale
- higher-order plasticity
- von mises
sources:
- id: R0004
  resource: /references/R0004.md
  title: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales
- id: R0014
  resource: /references/R0014.md
  title: 'Plasticity and Beyond: Microstructures, Crystal-Plasticity and Phase Transitions (CISM course flyer)'
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strain gradient plasticity is a family of continuum plasticity theories in which plastic strain gradients, associated with geometrically necessary dislocations, influence the response. Because these gradients introduce a material length scale, the framework captures size effects that classical plasticity cannot, where smaller specimens are stronger. The plastic free energy and yield behaviour depend on gradients of effective plastic strain, giving a length-scale-dependent response [^R0104][^R0004].

# Key facts

### Size effects and dislocations
- Classical plasticity has no material length scale and cannot predict size effects at micron or smaller scales, where smaller is stronger [^R0104].
- Geometrically necessary dislocations are associated with plastic strain gradients, while uniform work hardening is associated with statistically stored dislocations [^R0104].
- Strain gradient plasticity assumes geometrically necessary dislocations form from micron-scale gradients at densities comparable to or greater than statistically stored dislocations, increasing flow resistance [^R0004].
- A characteristic length scale in strain gradient plasticity has an absolute lower bound set by the number of dislocations needed in a representative volume element for meaningful averages [^R0004].

### Formulation
- The gradient-enhanced effective plastic strain uses a material length scale l and reduces to classical J2 plasticity when l is zero [^R0104].
- The yield condition is of von Mises (J2) type in the deviatoric Cauchy stress space, with the yield surface radius equal to the current yield stress sigma_Y [^R0104].
- The plastic part of the free energy is taken to reproduce the locked-in energy around dislocations; the coefficient Z(ep) is restricted to 0.9 <= Z <= 1 [^R0104].
- Setting Z=1 means all plastic work is dissipated and the free energy is then associated entirely with plastic strain gradients, reducing to the formulation proposed by Hutchinson (2012) [^R0104].
- Under proportional loading the rate-type analysis simplifies to the strain gradient J2 deformation theory of plasticity, where the total plastic strain is codirectional with the deviatoric stress [^R0104].

### Scope
- Higher-order models such as gradient plasticity or micropolar models at finite deformations are covered, with finite element formulations for both local and non-local continua [^R0014].
- Strong plastic strain gradients in polycrystalline aggregates are addressed [^R0014].

# Equations
- Gradient-enhanced effective plastic strain: $\bar{E}_p=\sqrt{e_p^2+l^2 e_{p,k}e_{p,k}}$, where $e_p$ is the effective plastic strain, $l$ the material length scale, and $e_{p,k}$ the gradient of $e_p$ [^R0104].
- Von Mises yield surface in deviatoric stress space: $\frac{3}{2}\sigma'_{ij}\sigma'_{ij}=\sigma_Y^2$, where $\sigma'_{ij}$ is the deviatoric stress and $\sigma_Y$ the current yield radius [^R0104].
- Plastic part of the Helmholtz free energy: $c_p=\int_0^{e_p}\sigma_0'(\bar e_p)\,d\bar e_p-\int_0^{e_p}Z(\bar e_p)\sigma_0'(\bar e_p)\,d\bar e_p$, where $\sigma_0$ is the flow stress as a function of effective plastic strain $e_p$ and $Z$ is the dissipated-fraction coefficient [^R0104].

# Related concepts

- [geometrically necessary dislocation](/hardening_microstructure/geometrically-necessary-dislocation.md)
- [size effect](/plasticity/size-effect.md)
- [discrete dislocation plasticity](/plasticity/discrete-dislocation-plasticity.md)
- [conventional crystal plasticity](/plasticity/conventional-crystal-plasticity.md)
- [micromorphic crystal plasticity](/plasticity/micromorphic-crystal-plasticity.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [plastic work](/hardening_microstructure/plastic-work.md)
- [free energy](/plasticity/free-energy.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [dislocation](/hardening_microstructure/dislocation.md)
- [yield surface](/plasticity/yield-surface.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)

[^R0004]: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales (2010), p. 15
[^R0014]: Plasticity and Beyond: Microstructures, Crystal-Plasticity and Phase Transitions (CISM course flyer) (2011), p. 2
[^R0104]: Mechanics of Materials: Plasticity (2016), p. 18, 19, 22
