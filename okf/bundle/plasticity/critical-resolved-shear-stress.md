---
type: Property
title: critical resolved shear stress
description: Shear stress on a slip or twin system at which glide or twinning begins, reached when the resolved shear stress on that system equals a critical value.
tags:
- crss
- slip
- schmid factor
- crystal plasticity
- hardening
- magnesium
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0009
  resource: /references/R0009.md
  title: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation
- id: R0010
  resource: /references/R0010.md
  title: Intermittent microplasticity in the presence of a complex microstructure
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0282
  resource: /references/R0282.md
  title: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
- id: R0295
  resource: /references/R0295.md
  title: Hardening behavior and texture evolution of TWIP steel during strain path change
- id: R0375
  resource: /references/R0375.md
  title: Deformation Twinning and High Strain Rate Deformation of HCP Metals - Paper Reviews
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The critical resolved shear stress (CRSS) is the shear stress on a given slip or twin system at which that system activates and plastic flow begins [^R0131][^R0282]. In uniaxial loading the applied stress needed to reach it is linked to the CRSS through the Schmid factor [^R0131]. Its value depends on composition and temperature and can rise with straining [^R0128][^R0282].

# Key facts

### Definition and activation
- Slip on a system is activated when the shear stress on it reaches the CRSS [^R0131][^R0416].
- In uniaxial tension the critical applied stress equals the CRSS divided by the Schmid factor cos(lambda)cos(phi) [^R0131].
- A slip system activates when its resolved shear stress reaches the CRSS, which rises with further straining [^R0282].
- CRSS depends on composition and temperature, and single crystals of different orientation need different tensile loads to slip [^R0128].

### Values and ratios reported
- Calibrated initial CRSS values for pyramidal slip about 40 MPa, prismatic slip about 20 MPa with saturation near 150 MPa, basal slip about 1 MPa; tensile twinning about 5 MPa [^R0131].
- The CRSS ratio sprism/sbasal in AZ31B polycrystals is about 2 to 2.5, roughly an order of magnitude lower than single-crystal estimates [^R0409].
- The CRSS ratio sprism/sbasal must be at most about 5 for both prismatic and basal dislocations to be present with the observed Schmid factors [^R0409].
- Pyramidal c+a slip becomes significant only when its CRSS ratio to prismatic slip falls below about 1.5 [^R0409].
- In simulations basal CRSS was fixed at 1, prismatic ratio fitted to 2.5, and tensile twinning CRSS fixed at 2 [^R0409].
- Prismatic and pyramidal slip require a larger CRSS than basal slip, making them harder to operate at room temperature in magnesium [^R0416].
- Rare earth additions such as cerium can change relative CRSS values, favouring pyramidal over prismatic slip at high Zener-Hollomon parameter [^R0416].
- For DX54 the initial CRSS of {110}<111> was 0.9 times that of {112}<111>; optimum values were 125 and 138 MPa respectively [^R0282].
- The {112}<111> system has a higher CRSS than {110}<111>, so {110}<111> is more active at the start of deformation [^R0282].
- For Ti-6Al-4V with low strain hardening the CRSS was kept constant; basal, prismatic and pyramidal values were 338 MPa, 352 MPa and 700 MPa [^R0009].
- Ti-6Al-4V alpha phase deformation is mainly accommodated by pyramidal c+a slip with twinning suppressed [^R0009].

### Dependence on microstructure and size
- Pure aluminium microcrystals show a finite sample-size effect, with flow stress decreasing with increasing diameter due to dislocation sampling statistics, source hardening and exhaustion hardening [^R0011].
- Pure Al microcrystals show lower flow shear stress at 5 um than at 2 um diameter, while Al-Cu microstructures show identical strength for both sizes [^R0010].
- Al-4.85wt%Cu microcrystals of all precipitate states show an average shear flow stress of 130-150 MPa with a spread of about 50 MPa, with no clear difference between microstructures within scatter [^R0011].

### Direction of motion and twinning
- The CRSS is independent of the direction of motion: reversed stress moves a dislocation in the opposite sense on the same plane [^R0375].
- A twin has a definite shear sense, so twinning is sensitive to loading direction under texture [^R0375].
- Twinning nucleation CRSS in ferroelastic tetragonal CTZ single crystals was investigated to test whether it follows a Schmid-like criterion [^R0011].

### Model formulations
- The long-range stress on a slip system is proportional to shear modulus, Burgers vector and the square root of the slip-system dislocation density, scaled by a geometric constant c1 [^R0003].
- Thermally activated glide velocity depends on an attempt frequency and an exponential Peierls term over k_B T, so it is temperature dependent [^R0003].
- In one model the CRSS is a Taylor-type back stress plus a Peierls thermal term [^R0003].
- In another model the CRSS is the sum of a Voce hardening term, a dislocation recombination term and a Bauschinger term [^R0295].
- In a model with a hardening coefficient matrix, the CRSS evolves with shear increments on all slip systems, including interactions [^R0291].
- In a crystal plasticity approach the CRSS was taken identical for all slip systems and slip-system hardening was neglected; a simple microscopic hardening law can still capture differential hardening [^R0407].

# Equations
- Long-range passing stress: $\tau_{pass}=c_1 G b \sqrt{\rho_{SSD}}$, where $c_1$ is a geometric constant, $G$ the shear modulus, $b$ the Burgers vector and $\rho_{SSD}$ the statistically stored dislocation density on the slip system [^R0003].
- Schmid law: $\tau_c = \sigma_c \cos(\lambda)\cos(\phi)$, where $\tau_c$ is the resolved shear stress, $\sigma_c$ the applied critical stress, $\lambda$ the angle to the slip direction and $\phi$ the angle to the slip-plane normal [^R0131].
- Schmid factor: $\mu = \cos\phi\cos\lambda$, with $\phi$ the angle between load and slip-plane normal and $\lambda$ the angle between load and slip direction [^R0131].
- Extended Voce law: $\tau = \tau_0 + (\tau_1 + h_1\gamma)\left(1-\exp\left(-\frac{\gamma h_0}{\tau_0}\right)\right)$, where $\tau_0$ is the initial CRSS, $\tau_1$ a back-extrapolated increment, $\gamma$ the accumulated shear, $h_0$ the initial hardening rate and $h_1$ the asymptotic (stage IV) hardening rate [^R0291].
- Plastic work rate minimised over slip rates: $\dot{W} = \sum_{s=1}^{N} \tau_c^{(s)} |\dot{\gamma}^{(s)}| \rightarrow \min$, where $\tau_c^{(s)}$ is the CRSS of system $s$ and $\dot{\gamma}^{(s)}$ its slip rate [^R0407].
- Under uniaxial tension, $\tau_{prism}/\tau_{basal}=M_{prism}/M_{basal}$ when both systems are activated together at the same applied stress [^R0409].

# Practical guidance
- Relative CRSS values between systems set their relative activity in simulations, so they control which deformation modes operate [^R0409][^R0282].

# Related concepts

- [schmid factor](/plasticity/schmid-factor.md)
- [slip system](/plasticity/slip-system.md)
- [solid solution strengthening](/hardening_microstructure/solid-solution-strengthening.md)
- [basal slip](/plasticity/basal-slip.md)
- [latent hardening](/hardening_microstructure/latent-hardening.md)
- [Voce hardening law](/hardening_microstructure/voce-law.md)
- [non-basal slip](/plasticity/non-basal-slip.md)
- [dislocation density hardening](/hardening_microstructure/dislocation-density-hardening.md)
- [shear modulus](/plasticity/shear-modulus.md)
- [slip rate](/plasticity/slip-rate.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [strain partitioning](/plasticity/strain-partitioning.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 203, 213, 215, 216
[^R0009]: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation (2022), p. 4, 6
[^R0010]: Intermittent microplasticity in the presence of a complex microstructure (2022), p. 12, 15
[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 95, 107
[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 10
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 14, 15, 39, 50
[^R0282]: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change (2025), p. 2, 8, 9, 10
[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 5
[^R0295]: Hardening behavior and texture evolution of TWIP steel during strain path change (2015), p. 3
[^R0375]: Deformation Twinning and High Strain Rate Deformation of HCP Metals - Paper Reviews (), p. 8
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 123
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 11, 17, 26, 27, 30
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 3, 12
