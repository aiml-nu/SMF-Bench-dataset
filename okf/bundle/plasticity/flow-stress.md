---
type: Property
title: flow stress
description: Flow stress is the instantaneous true stress needed to keep a metal deforming plastically, depending mainly on strain, strain rate, temperature and microstructure.
tags:
- flow stress
- plasticity
- hardening
- sheet metal
- constitutive law
- temperature
sources:
- id: R0126
  resource: /references/R0126.md
  title: A plane stress anisotropic plastic flow theory for orthotropic sheet metals
- id: R0133
  resource: /references/R0133.md
  title: Fundamentals of Metal Forming
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0318
  resource: /references/R0318.md
  title: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test
- id: R0326
  resource: /references/R0326.md
  title: The Application of Flow Stress Model to Sheet Metal Forming Simulation
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0419
  resource: /references/R0419.md
  title: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy
- id: R0422
  resource: /references/R0422.md
  title: Applications and capabilities of explosive forming
- id: R0427
  resource: /references/R0427.md
  title: Investigation of the thermo-mechanical properties of hot stamping steels
- id: R0436
  resource: /references/R0436.md
  title: 'Hot stamping of boron steel sheets with tailored properties: A review'
- id: R0437
  resource: /references/R0437.md
  title: Hot stamping of ultra-high strength steel parts
- id: R0439
  resource: /references/R0439.md
  title: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College
- id: R0452
  resource: /references/R0452.md
  title: Springback (AHSS Application Guidelines)
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0567
  resource: /references/R0567.md
  title: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Flow stress is the instantaneous true stress required to keep a metal deforming plastically. It is the material's resistance to plastic deformation and is the basis of analytic force estimates. It mainly depends on strain, strain rate, temperature and microstructure. The average flow stress over a strain range is the integral of the flow stress over strain divided by the strain.

# Key facts

### Dependence on strain and hardening
- Flow stress of common metals at room temperature increases with true strain, so the material strain-hardens; the steepness of the flow curve commonly decreases with increasing strain.[^R0317]
- Flow stress of most metals at room temperature is largely independent of strain rate and of moderate temperature rise; strain is then the main parameter increasing flow stress.[^R0317]
- Flow stress is modelled with a power law in which the strength coefficient K and strain hardening exponent n set its strain dependence.[^R0403]
- Tensile test flow curves must often be extrapolated beyond about 0.3 true strain for FE stamping simulation, and this extrapolation can cause significant simulation errors.[^R0318]
- Tensile test data only give reliable true uniaxial stress-strain up to the onset of necking, so flow stress beyond necking must be extrapolated or modelled for large-strain simulations.[^R0326]
- An enhanced isotropic hardening evolution law gives flexibility to describe full power-law uniaxial curves beyond 1% plastic strain at various loading orientation angles.[^R0126]
- The effective flow strength and the equal biaxial flow stress are independent of loading orientation angle in the continuity conditions.[^R0126]
- For a power-law flow curve, a larger K shifts stress proportionally without changing the deformation geometry in the bulge test.[^R0318]
- For AKDQ steel the bulge flow stress exceeded the tensile flow stress by 10 to 35%, the gap increasing with strain; for HS steel the maximum difference was 12%, and for aluminium AA 6111 about 6%.[^R0318]
- Layered compression tests on Gleeble showed deviations up to 20% from uniaxial tension tests, and von Mises and Hill 48 yield criteria deviate significantly under biaxial tension.[^R0436]
- Yield conditions are written in terms of the current flow stress of the element, which may increase with strain in strain-hardening materials.[^R0567]
- Yield and flow stress are instantaneous quantities; the theory assumes the strain increment is small so flow stress is constant.[^R0559]
- Yield strength is the minimum stress needed to start plastic flow; subsequent deformation needs larger flow stress.[^R0412]

### Dependence on strain rate
- Soft metals such as lead, zinc and tin have strain-rate-dependent flow stress even at room temperature.[^R0317]
- For AA 6082 the flow stress was slightly strain-rate dependent in cylinder compression tests at two constant speeds.[^R0317]
- Flow stress in warm and hot forming commonly increases with strain rate, so extrusion force rises with ram velocity.[^R0317]
- Flow stress of copper rises with strain rate, with a transition from mobility control to generation control at high strain rates.[^R0374]
- Increasing strain rate increases the stress level and the slope of the flow curve through enforced work hardening.[^R0427]
- Flow stress shows a sigmoidal rise at low strain rates because of grain growth during the test.[^R0419]
- Flow stress from tensile tests at high temperature is only valid up to a strain rate of about 1 per second with conventional digital image correlation, above which a faster system is required.[^R0439]
- Norton-Hoff type formulations were enhanced to predict flow stress up to strain rates of 10 1/s.[^R0436]

### Dependence on temperature
- Flow stress is only weakly affected by temperature in cold forming but depends strongly on temperature in hot forming.[^R0317]
- Hot forming can reduce flow stress by a factor of five to ten compared with cold forming, reducing the forming load accordingly.[^R0317]
- Over 500 to 850 °C, testing temperature was the main parameter influencing yield strength and hardening behaviour of hot stamping steel.[^R0436]
- Increasing temperature from 500 to 800 °C significantly reduces the flow stress and the work hardening exponent of 22MnB5.[^R0427]
- Increasing temperature reduces the flow stress level and the work-hardening exponent of 22MnB5.[^R0437]
- Flow stress of 22MnB5 mainly depends on strain rate, cooling rate and temperature; strain rate sensitivity above 650 °C comes from dynamic recovery and annihilation.[^R0437]
- At high temperature the work hardening of 22MnB5 is largely lost at 850 °C while still significant at 500 °C.[^R0439]
- Heating reduces the flow stress and Young's modulus of S500MC, which lowers the bending stiffness and moment in the heated area.[^R0550]
- Flow stress depends on temperature, so K and n in the flow curve vary with temperature.[^R0133]

### Microstructure and grain size
- For Al alloys with Si, flow stress depends strongly on whether Si is in precipitates or in solid solution.[^R0317]
- Flow stress of Ti-6Al-4V increases with grain size.[^R0419]
- For many metals flow stress is related to dislocation density by a square-root relation with material constants sigma0 and k.[^R0403]

### Pre-strain and springback
- Iron and mild steel pre-strained statically show a higher flow stress than those pre-strained dynamically.[^R0422]
- High purity aluminium often shows the reverse trend, with the largest benefit from dynamic pre-strain at small additional static strain.[^R0422]
- The flow stress at a given strain is the strength of the metal at that strain; the as-formed flow stress governs springback.[^R0452]
- Higher work hardening of DP and TRIP steels increases the deformed strength for the same strain, raising springback.[^R0452]

### Equivalent quantities
- The flow stress is the stress at which the material yields in simple tension (alpha = 0) and changes with the amount of deformation.[^R0412][^R0559]

# Equations
- Average flow stress: $Y_f=\frac{1}{\varepsilon_f}\int_0^{\varepsilon_f}\sigma\,d\varepsilon=\frac{K}{1+n}\varepsilon_f^n$, where $Y_f$ is the average flow stress, $\varepsilon_f$ the final strain, $\sigma$ the flow stress, $K$ the strength coefficient and $n$ the strain hardening exponent.[^R0133][^R0403]
- Power-law flow curve: $\bar{\sigma}=K\bar{\varepsilon}^{\,n}$, where $K$ is the strength coefficient, $n$ the strain hardening index, $\bar{\sigma}$ the effective stress and $\bar{\varepsilon}$ the effective strain.[^R0318]
- Flow stress from dislocation density: $\sigma_{flow} = \sigma_0 + k\sqrt{\rho_D}$, where $\rho_D$ is dislocation density (lines/cm²), and $\sigma_0$ and $k$ are material constants.[^R0403]
- Fitted AA 6082 flow stress via Zener-Hollomon parameter: $\sigma = \frac{1}{0.0102}\sinh^{-1}\left[\left(\dot{\varepsilon}\exp\frac{152176.632}{8.314T}\cdot 9.90\times10^{12}\right)^{1/7.643}\right]$, where $\dot{\varepsilon}$ is strain rate and $T$ is absolute temperature in kelvin.[^R0317]

# Practical guidance
- Hot forming reduces flow stress strongly, so forming loads are reduced accordingly.[^R0317]
- Use a flow curve extrapolated beyond necking with care, since extrapolation beyond about 0.3 true strain can cause significant FE simulation errors.[^R0318]
- Use a faster measurement system for high-temperature tensile flow stress above a strain rate of about 1 per second.[^R0439]

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [constitutive equation](/hardening_microstructure/constitutive-equation.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [springback](/springback_residual/springback.md)
- [anisotropic plasticity](/plasticity/anisotropic-plasticity.md)
- [plastic strain ratio](/plasticity/anisotropy-coefficient-r.md)
- [yield surface](/plasticity/yield-surface.md)
- [hot working](/hardening_microstructure/hot-working.md)

[^R0126]: A plane stress anisotropic plastic flow theory for orthotropic sheet metals (2006), p. 25, 35
[^R0133]: Fundamentals of Metal Forming (), p. 18
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 26, 46, 49, 128, 130, 131, 243, 353, 354
[^R0318]: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test (2004), p. 1, 3, 6
[^R0326]: The Application of Flow Stress Model to Sheet Metal Forming Simulation (2010), p. 1
[^R0374]: High strain rate properties of metals and alloys (2008), p. 16, 17
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 74, 156, 291, 292
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 47
[^R0419]: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy (1979), p. 3, 5, 8
[^R0422]: Applications and capabilities of explosive forming (2002), p. 18
[^R0427]: Investigation of the thermo-mechanical properties of hot stamping steels (2006), p. 3, 4
[^R0436]: Hot stamping of boron steel sheets with tailored properties: A review (2016), p. 6, 7, 9
[^R0437]: Hot stamping of ultra-high strength steel parts (2017), p. 3
[^R0439]: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College (2021), p. 3, 4
[^R0452]: Springback (AHSS Application Guidelines) (2021), p. 2, 6
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 118, 124
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 5
[^R0567]: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2
