---
type: Equation
title: von mises equivalent stress
description: Von Mises equivalent stress is a scalar measure of a multiaxial stress state, used to compare it with uniaxial flow stress and as the yield function in J2 plasticity.
tags:
- von mises
- equivalent stress
- yield function
- multiaxial stress
- plane stress
- j2 plasticity
aliases:
- von Mises equivalent stress
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0096
  resource: /references/R0096.md
  title: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity
- id: R0129
  resource: /references/R0129.md
  title: What Is the Difference Between Plane Stress and Plane Strain?
- id: R0340
  resource: /references/R0340.md
  title: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique
- id: R0501
  resource: /references/R0501.md
  title: An experimental study on the comparative assessment of hydraulic bulge test analysis methods
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The von Mises equivalent stress is a scalar stress measure computed from the Cauchy stress components of a general, possibly multiaxial, stress state. It reduces the complex stress state to a single value that can be compared with uniaxial yielding and flow stress. In the associated J2 model it serves as the yield function, with the flow direction given by the normality law.

# Key facts

### Definition and formulation
- The equivalent stress is computed from the three normal stress differences and the three shear stress components.[^R0017]
- It reduces a complex stress state to a single scalar regardless of the mix of normal and shear stresses.[^R0340]
- It is used as the yield function in the associated J2 model, with the flow direction defined by the normality law.[^R0096]

### Dependence on stress assumptions
- The value depends on the intermediate principal stress, so it changes between plane stress and plane strain assumptions.[^R0129]
- For thick objects, the von Mises stress differs significantly from all 2D solutions and converges toward the generalized plane strain solution only in the interior of fairly thick objects.[^R0129]
- The scalar depends on all three principal stresses, so its value differs between 2D formulations.[^R0129]

### Application to bulge tests
- For a thin sheet (thickness below one tenth of die radius, referred to as 50 in the study), plane stress is assumed and the membrane stress under pressure is P rho / (2t).[^R0501]
- For a spherical bulge under internal pressure in plane stress, the equivalent stress is used to convert pressure to flow stress.[^R0501]

### Local behaviour
- In necking regions the equivalent stress rises locally, which may activate more slip systems than in uniaxial stress.[^R0340]

# Equations
- Von Mises stress: $\sigma_{vM}=\sqrt{\frac{(\sigma_{11}-\sigma_{22})^2+(\sigma_{22}-\sigma_{33})^2+(\sigma_{33}-\sigma_{11})^2+6(\sigma_{12}^2+\sigma_{13}^2+\sigma_{23}^2)}{2}}$, where $\sigma_{vM}$ is the von Mises stress and $\sigma_{ij}$ are the Cauchy stress components.[^R0017]
- Equivalent stress with back stress: $\bar{\sigma}=\sqrt{\tfrac{3}{2}(\mathbf{s}-\mathbf{X}):(\mathbf{s}-\mathbf{X})}$, where $\mathbf{s}$ is the deviatoric stress and $\mathbf{X}$ is the back stress.[^R0096]
- Equivalent stress from pressure: $\sigma = \frac{P\rho}{2t}$, where $P$ is the internal pressure, $\rho$ is the bulge radius and $t$ is the apex thickness.[^R0501]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [logarithmic strain](/plasticity/logarithmic-strain.md)
- [associated flow rule](/plasticity/associated-flow-rule.md)
- [yield surface](/plasticity/yield-surface.md)
- [tresca equivalent stress](/plasticity/tresca-equivalent-stress.md)
- [plane stress](/plasticity/plane-stress.md)
- [plane strain](/plasticity/plane-strain.md)
- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [bulge radius](/testing_characterisation/bulge-radius.md)
- [dome apex thickness](/testing_characterisation/dome-apex-thickness.md)
- [flow curve](/hardening_microstructure/flow-curve.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 98
[^R0096]: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity (2019), p. 6
[^R0129]: What Is the Difference Between Plane Stress and Plane Strain? (2021), p. 13, 14, 15
[^R0340]: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique (2021), p. 11
[^R0501]: An experimental study on the comparative assessment of hydraulic bulge test analysis methods (2011), p. 3, 4
