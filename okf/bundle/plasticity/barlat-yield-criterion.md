---
type: Model
title: barlat yield criterion
description: The Barlat yield criterion is a non-quadratic orthotropic yield function for sheet metal under plane or general stress states, describing aluminium better than Hill's model.
tags:
- yield criterion
- barlat
- anisotropy
- orthotropic
- plane stress
- lankford coefficients
aliases:
- Barlat yield criterion
sources:
- id: R0032
  resource: /references/R0032.md
  title: Yield criteria for anisotropic elasto-plastic metals
- id: R0042
  resource: /references/R0042.md
  title: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions
- id: R0398
  resource: /references/R0398.md
  title: Springback in High Strength Anisotropic Steel
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
- id: R0514
  resource: /references/R0514.md
  title: Criteria for Predicting Skid Line by Simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Barlat yield criterion is a non-quadratic orthotropic yield function that generalises the Hershey/Hosford form to describe anisotropic yielding of sheet metal. It is derived from the Barlat and Lian (1989) orthotropic plane-stress yield function, which the authors extend with two added coefficients [^R0042][^R0032]. It is parameterised by anisotropy constants and an exponent m, and is used in LS-DYNA material model 36 [^R0398].

# Key facts

### Scope and behaviour
- The criterion describes aluminium better than Hill's model for general stress states; it is convex for m greater than 1 [^R0032].
- For isotropic parameters it reduces to Tresca or von Mises, depending on m [^R0032].
- The exponent m controls the curvature of the yield surface near uniaxial and balanced biaxial tension, as observed in polycrystals [^R0032].
- The general-stress criterion cannot describe the Bauschinger effect [^R0032].

### Parameters
- The model describes yield for materials with in-plane anisotropy; m is 6 for body-centred cubic and 8 for face-centred cubic lattices [^R0514].
- Anisotropy parameters a, c, h and p are obtained from r0, r45 and r90; p requires an iterative solution [^R0514].
- LS-DYNA model 36 combines isotropic elastic behaviour with an anisotropic plastic potential for in-plane anisotropic yielding [^R0398].

### Use in the study
- The Barlat exponent used was m = 2.0 [^R0398].
- An isotropic linear strain-hardening rule was adequate because plastic strain reversals were not significant [^R0398].
- The model was used to define yielding of both aluminium alloys in the simulation [^R0475].

# Equations
- Barlat yield function with anisotropy constants a, c and exponent m: $f = a|k_1+k_2|^m + a|k_1-k_2|^m + c|2k_2|^m = 2\sigma_{em}^m$, where $k_1, k_2$ are stress invariants and $\sigma_{em}$ is the equivalent yield stress [^R0514].
- Average Lankford coefficient in the sheet plane: $r_n=\frac{r_0+2r_{45}+r_{90}}{4}$, where $r_0$, $r_{45}$, $r_{90}$ are coefficients at 0, 45 and 90 degrees to the rolling direction [^R0514].
- Planar anisotropy measure: $\Delta r=\frac{r_0-2r_{45}+r_{90}}{2}$, the change of r with direction [^R0514].

# Practical guidance
- Use m = 6 for body-centred cubic and m = 8 for face-centred cubic materials [^R0514].
- Obtain a, c, h and p from r0, r45 and r90, solving for p iteratively [^R0514].
- An isotropic linear hardening rule may be adequate when plastic strain reversals are not significant [^R0398].

# Related concepts

- [hershey hosford yield criterion](/plasticity/hershey-hosford-yield-criterion.md)
- [orthotropic material](/plasticity/orthotropic-material.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [Karafillis-Boyce transformation](/plasticity/karafillis-boyce-transformation.md)
- [anisotropy](/plasticity/anisotropy.md)
- [lankford parameter](/plasticity/lankford-parameter.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [hockett-sherby flow curve](/plasticity/hockett-sherby-flow-curve.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [planar anisotropy](/plasticity/planar-anisotropy.md)

[^R0032]: Yield criteria for anisotropic elasto-plastic metals (1995), p. 16
[^R0042]: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions (2000), p. 2, 8
[^R0398]: Springback in High Strength Anisotropic Steel (2000), p. 4, 5
[^R0475]: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes (2021), p. 4
[^R0514]: Criteria for Predicting Skid Line by Simulation (2017), p. 5, 6, 8
