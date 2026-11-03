---
type: Model
title: J-integral
description: Path-independent contour integral equal to the energy release rate for cracked nonlinear elastic bodies, used to characterise crack-tip fields and fracture toughness Jc.
tags:
- fracture mechanics
- j integral
- energy release rate
- fracture toughness
- crack tip
- path independence
aliases:
- j integral
- j-integral
sources:
- id: R0056
  resource: /references/R0056.md
  title: Fracture mechanics based modelling of failure in advanced high strength steels
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
- id: R0276
  resource: /references/R0276.md
  title: On the Path-Dependence of the J-Integral Near a Stationary Crack in an Elastic-Plastic Material
- id: R0280
  resource: /references/R0280.md
  title: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The J-integral is a path-independent contour integral that equals the energy release rate of a cracked non-linear elastic body [^R0056][^R0276]. It was introduced into fracture mechanics by Cherepanov and Rice in 1967-1968 [^R0280]. It is used to characterise crack-tip stress and deformation fields and fracture toughness Jc [^R0056][^R0276].

# Key facts

### Definition and relation to linear elastic fracture
- J equals the energy release rate for a plane crack extension [^R0280].
- For linear elastic material, J is related to the stress intensity factors KI, KII and KIII, so J acts as an intensity factor analogous to K [^R0280].
- For a path outside the plastic zone in plane strain small-scale yielding, J equals (1-nu^2)/E times (KI^2 + KII^2) [^R0276].
- J is defined in ASTM E 1820 [^R0056].

### Path independence conditions
- J is path independent only under time-independent processes, no body forces, small strains, homogeneous hyperelastic material, plane stress or plane strain fields, and straight stress-free crack faces parallel to x1 [^R0280].
- For elastic-plastic materials, J is rigorously path independent only when deformation theory holds, or when flow theory reduces to deformation theory because loading is proportional at every point in the domain [^R0276].
- For mode III small-scale yielding in an elastic-power-law hardening material, flow theory mimics deformation theory so J is path independent; no equivalent proof exists for in-plane modes I and II [^R0276].
- Nonproportional plastic loading, for example from crack tip blunting under finite deformation, can make J evaluated on different paths differ [^R0276].
- Once plasticity occurs and the contour passes the plastic zone, J becomes path dependent because the deformation-theory assumption ignores stress re-arrangement from unloading or loading-direction changes [^R0280].
- In gross plasticity, path dependence is always an issue of numerical accuracy; the highest calculated J for increasing domain size is closest to the real far-field J [^R0280].
- The J-integral is path independent only in homogeneous domains; for heterogeneous materials an equivalent homogeneous far-field is used [^R0113].

### Fracture toughness and crack initiation
- Jc characterises fracture instability before significant stable tearing [^R0056].
- In one study Jc was taken as the J value at the maximum of the experimental load-displacement curve, which may differ from true crack onset by a small amount in ductile materials [^R0056].
- For tough materials with steep R-curve behaviour, Jc is conservative and a J-R curve should be determined [^R0056].
- Crack propagation starts when the J-integral normalised by Gc reaches 1, independent of the length scale l0 [^R0113].
- Because J is path dependent in gross plasticity, the far-field saturated value is the meaningful J; near-tip integrals are considered physically meaningless [^R0280].

### Numerical evaluation and reported values
- J was evaluated numerically with the virtual crack extension method in LS-DYNA/LS-PrePost, and can be evaluated from the far-field solution to avoid numerical errors close to the crack tip [^R0056].
- Numerically calculated Jc for DENT specimens was 136 kN/m2 at L=6 mm, 160 at L=8 mm, and about 181 to 182 kN/m2 for L=10, 12 and 16 mm [^R0056].
- The effective toughness of a particle-toughened interlayer was taken as the average of J-integral peak values from simulations with different random particle distributions [^R0113].
- Effective toughness Geff/Gc of an interlayer with stiff particles (Ep = 3.9, 9.8, 19.5 GPa, interface Gc 480 J/m^2) is about 1.05, 1.40 and 1.55; with a weak interface (Gc 120 J/m^2) it drops to about 0.58 to 0.63 [^R0113].

# Equations
- Contour form: $J = \int_\Gamma (W\,dy - T_i \frac{\partial u_i}{\partial x}\, ds)$, where $\Gamma$ is a path around the crack tip, $W$ strain energy density, $T_i$ traction, $u_i$ displacement [^R0056].
- Rice form: $J=\oint_{\Gamma}(W n_1-\sigma_{ij}n_j\,u_{i,1})\,d\Gamma$, with $\Gamma$ counterclockwise, $n_i$ outward unit normal components, $\sigma_{ij}$ stress, $u_{i,1}$ displacement gradient in x1 [^R0276][^R0280].
- Energy release rate: $J = G = -\frac{\partial \Pi}{\partial A}$, where $\Pi$ potential energy and $A$ crack area [^R0280].
- Virtual crack extension (area form): $J = \frac{1}{\Delta A_c}\int_A \sigma_{ij}\frac{\partial u_i}{\partial x_1} q\, dA$, where $\Delta A_c$ is the virtual increase in crack area and $q$ the virtual shift weight over area $A$ [^R0056].
- Linear elastic relation: $J = K_I^2/E$, where $K_I$ is the mode I stress intensity factor and $E$ Young's modulus [^R0113].
- Small-scale yielding, plane strain, path outside plastic zone: $J=\frac{1-\nu^2}{E}(K_I^2+K_{II}^2)$, where $K_{I}$, $K_{II}$ are mode I and II stress intensity factors, $E$ Young's modulus, $\nu$ Poisson's ratio [^R0276].

# Practical guidance
- Evaluate J from the far-field solution or with a domain-size sequence, taking the highest value for increasing domain size in gross plasticity, to avoid near-tip numerical error [^R0056][^R0280].
- For tough materials with steep R-curve behaviour, determine a J-R curve rather than relying on Jc alone [^R0056].

# Related concepts

- [fracture toughness](/formability_failure/fracture-toughness.md)
- [domain integral method](/process_design_simulation/domain-integral-method.md)
- [stress intensity factor](/formability_failure/stress-intensity-factor.md)
- [essential work of fracture](/testing_characterisation/essential-work-of-fracture.md)
- [virtual crack extension method](/process_design_simulation/virtual-crack-extension-method.md)
- [phase field damage model](/formability_failure/phase-field-damage-model.md)
- [particle toughened interlaminar region](/formability_failure/particle-toughened-interlaminar-region.md)
- [path-dependence of the J-integral](/formability_failure/path-dependence-of-the-j-integral.md)
- [small-scale yielding](/formability_failure/small-scale-yielding.md)
- [J2 flow theory of plasticity](/plasticity/j2-flow-theory-of-plasticity.md)
- [virtual crack extension](/process_design_simulation/virtual-crack-extension.md)
- [incremental plasticity](/plasticity/incremental-plasticity.md)

[^R0056]: Fracture mechanics based modelling of failure in advanced high strength steels (2017), p. 1, 2, 3, 4, 5, 7, 8
[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 55, 58, 59, 102, 103, 104
[^R0276]: On the Path-Dependence of the J-Integral Near a Stationary Crack in an Elastic-Plastic Material (2011), p. 1, 2, 3
[^R0280]: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity (2001), p. 2, 4, 6, 7, 11, 12, 27
