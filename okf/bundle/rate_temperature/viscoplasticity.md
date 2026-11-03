---
type: Model
title: viscoplasticity
description: Viscoplasticity is rate-dependent plastic or inelastic flow in which the flow stress depends on strain rate, often also on temperature, and is modelled with Anand, Chaboche, Perzyna, overstress or Norton-Hoff type laws.
tags:
- viscoplasticity
- strain rate
- rate sensitivity
- norton-hoff
- hot forming
- constitutive model
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
- id: R0435
  resource: /references/R0435.md
  title: 'Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling'
- id: R0450
  resource: /references/R0450.md
  title: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0581
  resource: /references/R0581.md
  title: 'Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Viscoplasticity describes rate-dependent inelastic material behaviour in which the flow stress depends on the plastic strain rate, and often on temperature. It is represented in the module by several material models, including Anand, Chaboche and Perzyna formulations, and by overstress or power-law relations. It matters for sheet forming, hot forming and high strain rate deformation.[^R0077][^R0104][^R0435][^R0581]

# Key facts

### Models available
- A number of different material models for creep and viscoplasticity are available in the module.[^R0077]
- The Anand model requires creep rate coefficient, activation energy, stress multiplier, stress sensitivity, saturation and hardening parameters, and deformation resistance sensitivity.[^R0077]
- Perzyna viscoplasticity uses a viscoplastic rate coefficient and a reference creep stress, with other settings as for the Chaboche model.[^R0077]
- Viscoplastic strain is one of the inelastic strain contributions considered in the decomposition of total strain.[^R0077]
- In the viscoplastic overstress model the overstress is the positive difference between the dynamic stress measure and the static stress at the same equivalent plastic strain.[^R0104]
- In quasi-static tests the viscosity coefficient is zero and the model reduces to time-independent von Mises isotropic hardening plasticity.[^R0104]
- The viscoplastic strain is incompressible, and the plastic strain rate is computed from the effective stress and the total strain rate through an overstress-type relation.[^R0456]
- An elastic viscoplastic material's stress update must include the elastic strain rate with the viscoplastic strain rate subtracted from the total strain rate.[^R0552]

### Strain rate and temperature effects
- Above about 0.5 times the melting temperature, thermally activated processes make flow stress depend on strain rate, so a strain rate hardening term replaces the pure strain hardening law.[^R0435]
- For AA6082 at 500 C the flow stress rises significantly as strain rate increases from 0.1 to 10 per s, showing a highly viscoplastic response.[^R0435]
- Flow stress decreases with increasing temperature because of higher dislocation mobility, diffusion controlled processes and more active recovery.[^R0435]
- For boron steel at hot stamping temperatures, peak force to fracture increases with increasing strain rate and decreasing temperature.[^R0450]
- Maximum equi-biaxial peak force was about 24 kN at 800 °C and 0.5 /s.[^R0450]
- Calculated strain distributions for a 3-decade change in punch velocity differed by only a few percent in maximum strain, so velocity dependence was small in those cases.[^R0456]
- The maximum strain rate in the studied examples was about 0.05 per second, whereas in actual stamping presses strain rates can reach about 10 per second, beyond the four decades of strain rate data used to build the model.[^R0456]
- Under Norton-Hoff behaviour with a rate sensitivity index of m=0.5 and constant strain rate, the stress obeys a differential equation that can be solved from zero initial stress.[^R0552]

### Norton-Hoff law
- The Norton-Hoff viscoplastic law gives equivalent stress as a power function of equivalent strain rate with consistency K and rate sensitivity index m.[^R0581]
- The consistency K is often taken to vary exponentially with temperature (K = K1 exp(beta/T)), reflecting an activation energy law, while m may be constant or vary linearly with temperature.[^R0581]

# Equations
- Viscoplastic flow rate: $D^p=\frac{1}{\zeta}\left(\sqrt{J_2}-k_s(\bar{W})\right)\frac{\sigma'}{\sqrt{J_2}}$, where $\zeta$ is the viscosity coefficient, $k_s$ the static shear yield stress, $J_2$ the second deviatoric stress invariant and $\sigma'$ the deviatoric stress.[^R0104]
- Flow stress: $\sigma = K \varepsilon^{N} \dot{\varepsilon}_P^{m}$, where $K$ is the stress constant, $\varepsilon$ the strain, $N$ the strain hardening exponent, $\dot{\varepsilon}_P$ the plastic strain rate and $m$ the strain rate hardening exponent.[^R0435]
- Power-law viscoplastic flow rule: $\dot{\varepsilon}_P = \left(\frac{\langle \sigma - R - k \rangle}{K}\right)^{n_1}$, where $R$ is isotropic hardening, $k$ the initial yield stress, $n_1$ the flow exponent and $K$ a viscosity-type constant.[^R0435]
- Norton-Hoff law: $\bar{\sigma} = \sqrt{3} K (\sqrt{3}\dot{\bar{\varepsilon}}^p)^m$, where $\bar{\sigma}$ is the equivalent stress, $K$ the consistency, $m$ the rate sensitivity index and $\dot{\bar{\varepsilon}}^p$ the equivalent plastic strain rate.[^R0581]
- Temperature dependence of consistency: $K(T) = K_1 \exp(\beta/T)$, where $K_1$ and $\beta$ are material constants and $T$ the absolute temperature.[^R0581]
- Rate of viscoplastic thickness-related strain (schematic, exact form partially garbled in the source): $\dot{\epsilon}_{vp} = \exp\left[\frac{1}{\sqrt{2}}\left(\sigma_1+\sigma_2\right)\right]$, linking strain rate to stress and thickness.[^R0456]

# Practical guidance
- Velocity dependence can be small in some sheet forming cases, but the model's strain rate data range may not cover real press strain rates of about 10 per second, which the notes identify as a limitation.[^R0456]

# Related concepts

- [creep](/rate_temperature/creep.md)
- [plasticity](/plasticity/plasticity.md)
- [multiplicative decomposition](/plasticity/multiplicative-decomposition.md)
- [rate-dependent plasticity](/rate_temperature/rate-dependent-plasticity.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [damage model](/formability_failure/damage-model.md)
- [dislocation density hardening](/hardening_microstructure/dislocation-density-hardening.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [hot stamping](/hardening_microstructure/hot-stamping.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [elastic-viscoplastic finite element method](/process_design_simulation/elastic-viscoplastic-finite-element-method.md)
- [strain-rate effects](/rate_temperature/strain-rate-effects.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 21, 213, 462, 466
[^R0104]: Mechanics of Materials: Plasticity (2016), p. 14, 15
[^R0435]: Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling (2012), p. 4, 5, 7, 8
[^R0450]: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions (2022), p. 20
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 393, 400, 401
[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 25, 27
[^R0581]: Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 17, 20
