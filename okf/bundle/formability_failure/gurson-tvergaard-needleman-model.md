---
type: Model
title: gurson tvergaard needleman model
description: The Gurson-Tvergaard-Needleman (GTN) model is a micromechanical porous-plasticity damage model that describes void nucleation, growth and coalescence to predict ductile fracture in metals and sheets.
tags:
- gtn model
- ductile fracture
- porous plasticity
- void growth
- damage mechanics
- sheet metal
aliases:
- gurson-tvergaard-needleman model
sources:
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0054
  resource: /references/R0054.md
  title: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Gurson-Tvergaard-Needleman (GTN) model is a porous-plasticity damage model that extends Gurson's modified von Mises yield criterion for porous metals. It uses a pressure-sensitive yield surface whose size shrinks as void volume fraction grows, and it describes void nucleation, growth and coalescence. It is used to predict ductile fracture and forming limits in sheet metal and is implemented in major finite element codes.[^R0407][^R0054][^R0353]

# Key facts

### Model structure
- The Gurson model replaces a porous material with a homogeneous material with a macroscopic pressure-sensitive yield criterion; porosity acts as a scalar damage parameter that shrinks the yield surface as it increases.[^R0407]
- Tvergaard and Needleman added semi-empirical parameters q1, q2, q3 and a pseudo-porosity to model void nucleation, coalescence and accelerated porosity growth.[^R0407][^R0054]
- The GTN model describes damage through void volume fraction, growth and coalescence, with failure assumed when the void fraction reaches one.[^R0353]

### Parameter values
- Commonly used values are q1 = 1.5, q2 = 1 and q3 = q1^2 = 2.25.[^R0407][^R0054]
- Typical reasonable values for metals are nucleation strain 0.3, standard deviation 0.22 and nucleation void volume fraction 0.04; failure void fraction 0.12 and critical coalescence fraction 0.08.[^R0054]
- Reference parameters in another study use nucleation strain 0.3 with standard deviation 0.1, and coalescence at critical void volume fraction fc = 0.15 with failure at void volume fraction 0.25.[^R0550]
- The two sources give different nucleation standard deviations (0.22 and 0.1) and different coalescence/failure values (0.08/0.12 and 0.15/0.25); both are kept as reported.[^R0054][^R0550]

### Void evolution behaviour
- Void growth and nucleation do not occur when the element stress state is compressive.[^R0550]
- In the GTN model voids do not grow under pure shear, yet failure can occur under pure shear through void locking by hard inclusions and nucleation at high plastic strain.[^R0353]
- Void nucleation is strain controlled and follows a normal distribution.[^R0550]

### Forming limits and sheet instability
- Combining the MK model with the Gurson damage model lets both void evolution and sheet instability contribute to predicted necking and limit strains.[^R0407]
- In combined Gurson and MK models, limit strains decrease as the initial void volume fraction in the inhomogeneous zone increases.[^R0407]
- Void nucleation has a significant effect on forming limit strains of biaxially stretched sheets.[^R0407]
- Zadpoor et al. found that phenomenological ductile fracture models predict forming limits with better accuracy and lower computational cost than combined GTN and MK models.[^R0407]

### Applicability and limitations
- A known limitation is that the GTN model cannot model discrete fracture, but it can be combined with discrete crack models.[^R0054]
- Damage models are mesh-size dependent and have high computational cost.[^R0353]
- Simulations of notched bars using the GTN model are now routine.[^R0050]
- The GTN model predicted both mean ductility and scatter, and the size effect, in duplex stainless steel when random damage nucleation was included.[^R0050]
- The GTN model is the classical framework against which void growth and damage delay in materials with tension-compression asymmetry are compared.[^R0055]

# Equations
- GTN yield function: $\Phi(\sigma,\sigma_m,f^*)=\frac{\sigma^2}{\sigma_y^2}+2f^*q_1\cosh\left(\frac{3}{2}q_2\frac{\sigma_m}{\sigma_y}\right)-(1+q_3 f^{*2})=0$, where $\sigma$ is von Mises equivalent stress, $\sigma_m$ hydrostatic (mean) stress, $\sigma_y$ matrix yield stress, $f^*$ modified void volume fraction, and $q_1,q_2,q_3$ fitting parameters with $q_3=q_1^2$.[^R0054]
- Equivalent form with porosity $f$: $\left(\frac{\sigma_{eq}}{\sigma_0}\right)^2+2q_1f\cosh\left(\frac{3q_2}{2}\frac{\sigma_m}{\sigma_0}\right)-(1+q_3f^2)=0$, where $\sigma_0$ is matrix yield stress and $f$ porosity.[^R0407]
- Void volume fraction rate: $\dot f=(1-f)\dot\varepsilon^p_{kk}+A\dot\varepsilon^p$, where the first term is growth from plastic hydrostatic strain and the second is nucleation.[^R0054]
- Porosity growth from matrix incompressibility: $\dot f=(1-f)\dot\varepsilon_m^p$, where $\dot\varepsilon_m^p$ is the mean plastic strain rate.[^R0407]
- Growth rate: $\dot{f}_{growth}=(1-f)\,I:D^{P}$, where $I$ is the identity tensor and $D^P$ the plastic strain rate tensor.[^R0550]
- Nucleation rate: $\dot{f}_{nucleation}=A\,\dot{\varepsilon}^{P}$, where $\dot{\varepsilon}^{P}$ is the effective plastic strain rate.[^R0550]
- Nucleation parameter: $A=\frac{f_N}{S_N\sqrt{2\pi}}\exp\left[-\frac{1}{2}\left(\frac{\varepsilon^p-\varepsilon_N}{S_N}\right)^2\right]$, where $f_N$ is the void-nucleating particle volume fraction, $\varepsilon_N$ the mean nucleating strain and $S_N$ its standard deviation.[^R0550]

# Practical guidance
- Commonly used parameter values are q1 = 1.5 and q2 = 1 for most metals, giving q3 = 2.25.[^R0054][^R0407]
- Use typical metal values of nucleation strain 0.3, standard deviation 0.22, nucleation void fraction 0.04, failure void fraction 0.12 and critical coalescence fraction 0.08 as a starting point.[^R0054]
- Account for mesh-size dependence and computational cost when using damage models.[^R0353]
- Combine with discrete crack models if discrete fracture must be represented.[^R0054]

# Related concepts

- [ductile fracture](/formability_failure/ductile-fracture.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [void growth](/formability_failure/void-growth.md)
- [void nucleation](/formability_failure/void-nucleation.md)
- [size effect](/plasticity/size-effect.md)
- [necking](/formability_failure/necking.md)
- [void nucleation and growth](/formability_failure/void-nucleation-and-growth.md)
- [void coalescence](/formability_failure/void-coalescence.md)
- [void volume fraction](/formability_failure/void-volume-fraction.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [damage model](/formability_failure/damage-model.md)
- [yield criterion](/plasticity/yield-criterion.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 68, 70
[^R0054]: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests (2013), p. 6, 7, 8
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 38
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 9
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 136, 137, 142, 284, 285, 286, 287
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 99, 110
