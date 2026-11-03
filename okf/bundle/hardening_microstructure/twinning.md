---
type: Phenomenon
title: twinning
description: Twinning is a shear-induced lattice reorientation deformation mechanism, prominent in hcp metals with few slip systems, that is sign-sensitive and drives asymmetric hardening and texture change.
tags:
- twinning
- hcp metals
- magnesium
- hardening
- texture
- yield asymmetry
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0338
  resource: /references/R0338.md
  title: An analysis of microstructural and thermal softening effects in dynamic necking inception
- id: R0400
  resource: /references/R0400.md
  title: 'Time-Dependent Springback of Various Sheet Metals: An Experimental Study'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Twinning is a deformation mechanism in which shear reorients regions of the crystal lattice, so that the lattice accommodates shape change in addition to slip. It is especially important in polycrystals of HCP metals, which have few slip systems and tend to deform by twinning as well as slip [^R0043]. Mechanical twinning and detwinning in hcp metals such as magnesium drive asymmetric hardening and hysteresis [^R0100][^R0338].

# Key facts

### Occurrence and role
- HCP metals have few potential slip systems and therefore tend to deform by twinning as well as slip; twinning may become the dominant mechanism in low-symmetry metals [^R0043].
- Twinning is triggered by plastic deformation, complements slip, and increases flow stress and strain hardening [^R0338].
- In hcp alloys, mechanical twinning together with slip causes rapid texture changes and strong directional hardening or softening, which makes these materials hard to model [^R0407].
- In CTZ microcrystals, dislocation-induced twinning occurred alongside ferroelastic domain nucleation and dislocation plasticity [^R0011].

### Stress sign sensitivity and asymmetry
- Twinning, unlike slip, is sensitive to the sign of the applied stress: a twin that forms under a shear stress will not form under a shear stress of opposite sign, which gives HCP metals strong tension-compression yield asymmetry [^R0043].
- The SD effect in HCP materials is attributed mainly to the twinning mechanism, which requires a yield surface with an odd power of J3 [^R0043][^R0043].
- In AZ31 magnesium alloy, {10-12} tensile twinning dominates compressive deformation, and pre-tension increases the critical shear stress for twin activation, raising compressive yield strength from 66 MPa at 0% pre-strain to 116 MPa at 10% [^R0100].
- Extension twins formed under pre-compression along the extrusion direction can detwin on reverse loading, which strongly affects anisotropic response in magnesium alloys [^R0100].

### Hardening and barrier effects
- Twins act as barriers to basal slip in HCP metals, increasing strength but reducing ductility [^R0100].
- Twin spacing acts like a Hall-Petch term: strengthening scales with the inverse of average distance between twins [^R0338].
- For the high threshold case, the strain hardening from twinning is maximal near plastic strain 0.2 and twinning stops at about 0.3 when DRX starts [^R0338].

### Orientation-specific behaviour
- For c-axis contraction, {10-11} twinning activates only at very high stresses where void nucleation occurs [^R0416].
- For c-axis extension, {10-12} twinning is of little help because it abruptly rotates the texture into c-axis contraction and hardens it [^R0416].
- Difficulty forming magnesium below 150 C is attributed to lack of deformation modes and to the consequences of twinning, especially under c-axis contraction [^R0416].

### Springback and creep
- Mg alloy sheet showed a small amount of twinning after springback, possibly affecting its elapsed-time dependency, while CP-Ti twinning was negligible after release [^R0400].
- Twinning activity is expected to yield smaller creep strain at room temperature, and it differs between tension and compression [^R0400][^R0400].

# Equations
- $\chi = \frac{2t(1-f_{twins})}{f_{twins}}$, where $\chi$ is the average distance between twins, $t$ is the average twin width, and $f_{twins}$ is the twin volume fraction [^R0338].

# Practical guidance
- Magnesium forming at room temperature is limited by twinning, which accommodates c-axis strain and hardens or rotates texture [^R0416].

# Related concepts

- [slip](/hardening_microstructure/slip.md)
- [ferroelastic domain nucleation](/plasticity/ferroelastic-domain-nucleation.md)
- [dislocation plasticity](/plasticity/dislocation-plasticity.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [third deviatoric stress invariant](/plasticity/third-deviatoric-stress-invariant.md)
- [yield asymmetry](/plasticity/yield-asymmetry.md)
- [basal slip](/plasticity/basal-slip.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [dynamic recrystallization](/hardening_microstructure/dynamic-recrystallization.md)
- [yield stress](/plasticity/yield-stress.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 115
[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 31, 32, 40
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 60, 63, 67
[^R0338]: An analysis of microstructural and thermal softening effects in dynamic necking inception (2015), p. 4, 5, 17, 18
[^R0400]: Time-Dependent Springback of Various Sheet Metals: An Experimental Study (2020), p. 4, 7
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 103
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 20
