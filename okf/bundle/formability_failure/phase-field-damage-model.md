---
type: Model
title: phase field damage model
description: Regularised variational phase-field approach that represents cracks and damage as a diffuse scalar field approximating Griffith fracture.
tags:
- phase field
- fracture
- damage
- regularisation
- griffith
- crack
sources:
- id: R0002
  resource: /references/R0002.md
  title: Microstructural Inelastic Fingerprints and Data-Rich Predictions of Plasticity and Damage in Solids
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The phase field damage model is a continuum approach in which a scalar phase field d, ranging from 0 (intact) to 1 (loss of full strength), regularises sharp cracks and localisation over a length scale l0. It approximates Griffith fracture energy as l0 tends to zero [^R0113]. Variants exist that split tension and compression responses so that damage depends on the sign of local volume change [^R0113]. The model is implemented by alternately solving for displacement and phase field [^R0113][^R0002].

# Key facts

### Formulation
- The phase field d ranges from 0 (intact) to 1 (loss of full strength), and l0 sets the approximated width of the damaged zone [^R0113].
- As l0 tends to zero the regularised energy converges to elastic energy plus Griffith surface energy with fracture toughness Gc [^R0113].
- The symmetric regularised model gives the same damage response in tension and compression, which is not realistic for many materials, and allows unphysical interpenetration of crack faces [^R0113].
- Amor et al. split strain energy into spherical and deviatoric parts so damage depends on the sign of local volume change, giving asymmetric tension and compression behaviour [^R0113].
- Miehe et al. assume damage is driven solely by dilatational and positive principal strain; their model leads to a linear pressure modified von Mises yield relation [^R0113].
- Damage can be defined from stiffness reduction as d = sqrt(1 - C/C0), where C is the damaged and C0 the undamaged elastic coefficient [^R0002].

### Numerical implementation
- The model is implemented in the MEMOSA code by alternately solving a structure problem for displacement with fixed phase field and a fracture problem for phase field with fixed displacement, iterated until equilibrium [^R0113].
- Linear or second order phase field damage formulations can be selected, and the fracture problem is solved implicitly for the phase field [^R0113].
- Crack tip position and volumetric and deviatoric stress and strain invariants are evaluated at the location of minimum phase field value as post-processing outputs [^R0113].
- Mesh size h must satisfy h much smaller than l0; with l0/h at least 4 the J-integral is within 2% of Gc, while l0/h=2 overestimates toughness by about 4.6% [^R0113].

### Calibration and failure prediction
- The Miehe et al. formulation calibrated for PMMA uses two parameters: fracture toughness Gc and length scale l0; l0 controls the damage band width while Gc is treated as a true material property [^R0113].
- Failure is predicted earlier for larger l0 because the ratio Gc/l0 sets the strain energy density at failure [^R0113].
- In the yield study, failure is defined as the deformation state where the rate of external work per unit volume reaches a maximum; a stress drop marks this maximum for all loading cases except compressive hydrostatic states with beta=1 and negative volumetric stress [^R0113].
- In the model binary FCC alloy, fracture occurs at a loading stress of about 100 MPa, controlled by linear elastic fracture mechanics and by quasi-brittle fracture induced by inclusions [^R0002].
- The model computes plastic distortion on all 12 FCC slip systems and each full simulation takes about 4 days on one CPU [^R0002].

# Equations
- Damage from stiffness: $d=\sqrt{1-C_{ijkl}/C^0_{ijkl}}$, where $d$ is the scalar damage variable, $C_{ijkl}$ the current elastic stiffness and $C^0_{ijkl}$ the undamaged stiffness [^R0002].
- Regularised fracture energy: $W_f[\Gamma]=\int_\Gamma G_c\,d^2x \approx \int_V G_c\left(\frac{d^2}{4l_0}+l_0|\nabla d|^2\right)d^3x$, where $G_c$ is fracture toughness, $d$ the phase field and $l_0$ the length scale [^R0113].
- Homogeneous damage solution: $d=\frac{a[\varepsilon]}{a[\varepsilon]+\frac{G_c}{4l_0}}$, where $a$ is the elastic energy density and $G_c/(4l_0)$ the critical energy term [^R0113].

# Practical guidance
- Use a mesh with h much smaller than l0; l0/h of at least 4 keeps the J-integral within 2% of Gc [^R0113].
- Avoid l0/h=2, which overestimates toughness by about 4.6% [^R0113].

# Related concepts

- [fracture toughness](/formability_failure/fracture-toughness.md)
- [elastic instability mode](/testing_characterisation/elastic-instability-mode.md)
- [damage](/formability_failure/damage.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [fracture](/formability_failure/fracture.md)
- [crack length scale parameter](/formability_failure/crack-length-scale-parameter.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [amorphous polymer](/formability_failure/amorphous-polymer.md)
- [variational approach to fracture](/process_design_simulation/variational-approach-to-fracture.md)
- [finite volume method](/process_design_simulation/finite-volume-method.md)
- [alternate minimization](/process_design_simulation/alternate-minimization.md)
- [J-integral](/formability_failure/j-integral.md)

[^R0002]: Microstructural Inelastic Fingerprints and Data-Rich Predictions of Plasticity and Damage in Solids (2020), p. 3, 7, 11
[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 15, 25, 26, 51, 52, 57, 58, 62, 85, 86, 89, 150, 151, 152, 154
