---
type: Phenomenon
title: slip system
description: A slip system is a crystallographic combination of a slip plane and a slip direction along which dislocation glide and plastic shear occur.
tags:
- slip system
- dislocation glide
- crystal plasticity
- schmid factor
- bcc
- fcc
aliases:
- slip systems
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0281
  resource: /references/R0281.md
  title: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals
- id: R0282
  resource: /references/R0282.md
  title: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change
- id: R0301
  resource: /references/R0301.md
  title: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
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
A slip system is a combination of a crystallographic slip plane and a slip direction along which dislocations glide during plastic deformation [^R0403][^R0301]. The slip direction is the direction of maximum atomic density in the slip plane [^R0403]. Plastic shear is summed over slip systems, and the system most favourably oriented starts to slip first [^R0403].

# Key facts

### Slip systems by crystal structure
- Face-centred cubic: 12 {111}<110> slip systems are assumed for FCC plasticity [^R0406][^R0416].
- Face-centred cubic austenitic steel: all 12 slip systems are assumed active in the simulations, with deformation twinning ignored [^R0301].
- Body-centred cubic: the model uses 48 systems of type {110}<111>, {112}<111> and {123}<111>, or 24 systems without {123} [^R0406].
- Body-centred cubic ferrite: the crystal plasticity model uses 24 slip systems built from {110} and {112} planes with <111> directions [^R0003][^R0282].
- Body-centred cubic ferrite: plastic deformation is modelled exclusively on {110}<111> systems in one model [^R0003], while another model uses 12 systems in each of the {110}<111> and {112}<111> families [^R0282]. These sources differ in the systems included, so both are kept.
- Hexagonal close-packed magnesium: at ambient temperature the main modes are basal slip and {10-12} twinning, with two independent slip systems, so the von Mises criterion is not satisfied by slip alone [^R0416]. The considered modes include basal <a> {0001}<11-20>, prismatic <a> {1-100}<11-20>, pyramidal <a+c> {11-22}<11-23> and tensile twin {10-12}<10-11> [^R0131].
- Pyramidal <c+a> slip in magnesium gives five independent systems but has a larger slip vector and higher critical resolved shear stress, so it requires high-temperature activation [^R0416].
- Aluminium: 12 {111}<110> systems with five independent systems satisfy the von Mises criterion [^R0416].

### Activity and strain path
- In BCC ferritic steel at ambient temperature {110}<111> is primary and {112}<111> or {211}<111> is secondary [^R0282][^R0003].
- Under uniaxial and biaxial deformation, {110}<111> activity decreased with strain while {112}<111> activity increased, becoming more active than {110}<111> at equivalent strain 0.04 (uniaxial) and 0.11 (biaxial) [^R0282].
- A sharp increase in the number of active slip systems occurs at the strain path transition [^R0282].
- Excluding {123}<111> slip raises BCC limit strains at equi-biaxial stretching; for MK-FC it rises from 0.53 to 0.97 [^R0406].
- Activation of additional slip systems after combined loading contributes to yield surface anisotropy in Ti-Cu bimetal [^R0100].

### Non-Schmid and critical stress
- Non-Schmid dyadic terms with weights a1, a2 and a3 represent twinning, anti-twinning and tension-compression asymmetry in BCC metals; the custom values used are 0.22, 0.16 and -0.64 [^R0003].
- Critical resolved shear stress on a slip system governs when it starts to slip; favourably oriented grains reach it more easily [^R0301].
- The plastic slip amount depends mainly on the ratio of resolved shear stress to its critical value [^R0094].
- Plastic deformation by slip is irreversible, occurs on specific planes and directions, and is dominant at low homologous temperatures [^R0131].
- Schmid factor orientation stiffness of slip systems near martensite correlates with stress localization [^R0003].

### Modelling limits
- In one constitutive model the stationary shearing rate depends only on the shear stress resolved on each system, so single and multislip states are not distinguished, limiting its use for single crystals [^R0281].
- Crystal plasticity models track the plastic shearing rate per system [^R0094].

# Equations
- $\tilde{\tau}^\alpha=\frac{1}{\beta^\alpha}\tau^\alpha$ where $\tilde{\tau}^\alpha$ is the effective resolved shear stress on slip system $\alpha$, $\tau^\alpha$ is the resolved shear stress on that system and $\beta^\alpha$ is its scalar damage parameter [^R0407].
- The Schmid tensor is the dyadic product of the normalised slip direction and slip plane normal; the resolved shear stress is its projection onto the stress [^R0003].
- The plastic deformation gradient is a sum of shear rates over all slip systems [^R0094][^R0407].

# Practical guidance
- Excluding {123}<111> slip in BCC models raises predicted limit strains at equi-biaxial stretching [^R0406].

# Related concepts

- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [non-schmid effect](/plasticity/non-schmid-effect.md)
- [resolved shear stress](/plasticity/resolved-shear-stress.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [crystal plasticity finite element model](/process_design_simulation/crystal-plasticity-finite-element-model.md)
- [schmid factor](/plasticity/schmid-factor.md)
- [orowan equation](/plasticity/orowan-equation.md)
- [deformation gradient multiplicative decomposition](/plasticity/deformation-gradient-multiplicative-decomposition.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)
- [texture analysis](/testing_characterisation/texture-analysis.md)
- [hcp metal deformation](/plasticity/hcp-metal-deformation.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 145, 146, 208, 209, 210, 211, 213, 214
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 4, 6
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 12, 13
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 14, 20
[^R0281]: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals (1970), p. 10
[^R0282]: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change (2025), p. 2, 7, 9, 10
[^R0301]: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks (2025), p. 2, 3, 4
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 18, 35
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 207, 212, 213, 214
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 330, 331, 332
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 1, 3
