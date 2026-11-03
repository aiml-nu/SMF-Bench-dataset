---
type: Phenomenon
title: creep
description: Time-dependent inelastic deformation under sustained stress, typically at elevated temperature, described by primary, secondary and tertiary regimes and constitutive laws such as Norton and Norton-Bailey.
tags:
- creep
- time-dependent
- norton law
- creep rate
- high temperature
- springback
sources:
- id: R0013
  resource: /references/R0013.md
  title: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0319
  resource: /references/R0319.md
  title: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1
- id: R0400
  resource: /references/R0400.md
  title: 'Time-Dependent Springback of Various Sheet Metals: An Experimental Study'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Creep is time-dependent inelastic (permanent) deformation under constant stress or constant strain, relevant to power plant components. It occurs under stress well below yield at high temperature, and in some notes the rate of elastic strain itself depends on stress. Its evolution in austenitic steels is affected by prior cyclic plasticity.[^R0077][^R0319][^R0013]

# Key facts

### Regimes
- Primary creep strain rate decreases with time to a minimum steady-state value; secondary creep has an almost constant rate; tertiary creep accelerates until failure.[^R0077]
- Secondary creep is usually the dominant process; tertiary creep accounts for only a small fraction of structure lifetime.[^R0077]
- The total creep rate is split into primary, secondary and tertiary contributions.[^R0077]

### Constitutive models
- The Norton creep law uses a creep rate coefficient A, reference creep stress (default 1 MPa), stress exponent n, and optionally an Arrhenius temperature dependence with activation energy Q.[^R0077]
- Norton-Bailey adds a hardening exponent m with either time hardening (time shift and reference time) or strain hardening (effective creep strain shift and reference time).[^R0077]
- Navarro-Herring and Coble models are diffusion-controlled and depend on diffusivity, Burgers vector and grain diameter.[^R0077]
- The structural mechanics module includes Norton, Norton-Bailey, Garofalo, Navarro-Herring, Coble and Weertman creep laws.[^R0077]
- Creep strain is one of the inelastic strain contributions that can be subtracted from total strain to obtain elastic strain.[^R0077]

### Mechanisms
- Creep is controlled by diffusion-based dislocation climb, which can be treated as a two-step process of climbing past obstacles followed by gliding.[^R0013]
- Creep strain is generally larger in hcp metals than in fcc and bcc metals, attributed to few active slip systems at room temperature allowing easy dislocation motion.[^R0400]

### Effects of prior deformation and microstructure
- Creep tests at 90% of 0.2% proof stress for 20 min gave the largest creep strain for CP-Ti, followed by Mg alloy, steel and Al alloy in virgin sheets.[^R0400]
- Ten percent pre-strain strongly changes creep: CP-Ti and Mg alloy still show large creep, while steel and Al alloy show quite small creep.[^R0400]
- A 10% pre-strain was chosen because bending and unbending at the die shoulder in draw bending yields roughly that equivalent plastic strain.[^R0400]
- Prior cyclic or plastic deformation changes subsequent creep strain accumulation and creates grain-to-grain differences in creep rate (creep inhomogeneity).[^R0013]
- Cold work can change creep rate and rupture strength, and fine grains produced by recrystallization can increase creep rate and reduce rupture strength.[^R0319]
- Creep has been proposed as a driver of elapsed-time springback change, with dependence on crystal structure and pre-strain.[^R0400]

### Loading behaviour
- Creep causes strain accumulation under load-controlled dwells and stress relaxation under displacement-controlled (strain) dwells.[^R0013]

# Equations
- Total creep rate: $\dot{\varepsilon}^{cr}=\dot{\varepsilon}^{cr1}+\dot{\varepsilon}^{cr2}+\dot{\varepsilon}^{cr3}$, where $\dot{\varepsilon}^{cr}$ is the total creep strain rate and $\dot{\varepsilon}^{cr1}$, $\dot{\varepsilon}^{cr2}$, $\dot{\varepsilon}^{cr3}$ are the primary, secondary and tertiary creep rate contributions.[^R0077]

# Practical guidance
- Account for prior pre-strain and cold work when predicting creep, since they can strongly change creep strain and rupture strength.[^R0400][^R0319]

# Related concepts

- [viscoplasticity](/rate_temperature/viscoplasticity.md)
- [stress relaxation](/springback_residual/stress-relaxation.md)
- [creep inhomogeneity](/hardening_microstructure/creep-inhomogeneity.md)
- [recovery](/hardening_microstructure/recovery.md)
- [superposition of power laws](/rate_temperature/superposition-of-power-laws.md)
- [viscoelastic material](/rate_temperature/viscoelastic-material.md)
- [norton creep law](/rate_temperature/norton-law.md)
- [norton-bailey law](/rate_temperature/norton-bailey-law.md)
- [plasticity](/plasticity/plasticity.md)
- [multiplicative decomposition](/plasticity/multiplicative-decomposition.md)
- [creep temperature](/rate_temperature/creep-temperature.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)

[^R0013]: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells (2020), p. 6, 7, 10, 21
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 21, 213, 235, 323, 324, 459, 460
[^R0319]: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1 (2010), p. 5, 9
[^R0400]: Time-Dependent Springback of Various Sheet Metals: An Experimental Study (2020), p. 2, 3, 4
