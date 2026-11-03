---
type: Phenomenon
title: dynamic recrystallization
description: Dynamic recrystallization is grain restructuring that occurs during deformation at elevated temperature, driven by stored energy and producing softening, texture change and grain refinement.
tags:
- dynamic recrystallization
- hot deformation
- softening
- grain refinement
- texture
- magnesium alloys
aliases:
- dynamic recrystallisation
sources:
- id: R0112
  resource: /references/R0112.md
  title: Introduction (Chapter 1)
- id: R0338
  resource: /references/R0338.md
  title: An analysis of microstructural and thermal softening effects in dynamic necking inception
- id: R0371
  resource: /references/R0371.md
  title: Strain Hardening in Aerospace Alloys
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
- id: R0419
  resource: /references/R0419.md
  title: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dynamic recrystallization (DRX) is recrystallization that occurs during deformation at elevated temperature, involving nucleation and growth of strain-free grains. It is important in hot working and creep and causes local softening. Its onset is commonly triggered by a critical strain, critical dislocation density, or critical stored energy of cold work.[^R0338][^R0112]

# Key facts

### Onset and softening
- DRX onset is commonly triggered by a critical strain, a critical dislocation density, or a critical stored energy of cold work; one model uses a stored energy threshold U_DRX.[^R0338]
- Once the threshold is reached, removal of dislocations lowers stored energy, causing decreased flow stress and hardness and increased ductility, which can localize deformation.[^R0338]
- In a titanium alloy model, a higher DRX threshold energy delays DRX onset; with U_DRX = U* the onset of slight strain softening occurs at a plastic strain of about 0.75.[^R0338]
- DRX destabilises the material (raises the critical perturbation growth) at low strains for low threshold energies, while twinning stabilises it.[^R0338]
- A serrated stress-strain curve at a strain rate of 5e-3/s in Ti-6Al-4V indicates dynamic recrystallization.[^R0419]

### Occurrence in shear bands and high strain rate
- Onset of dynamic recrystallisation was used as a physical criterion for modelling adiabatic shear band propagation in 4340 steel and OFHC copper.[^R0374]
- Progressive subgrain misorientation recrystallisation was observed within shear bands during SHPB testing of interstitial free steel.[^R0374]

### Magnesium alloys
- In AZ31B, dynamic recrystallization was observed after tests at the highest temperatures and produces a flow curve peak at about 200 C and above.[^R0409]
- Dynamic recrystallization alone does not explain the sharp drop of r-value with temperature.[^R0409]
- In AZ31 at high temperature, incipient dynamic recrystallization occurs by bulging of high-angle grain boundaries, forming necklace structures.[^R0416]
- Stress-induced grain rotation during dynamic recrystallization can progressively increase misorientation and randomize texture, with the effect depending on grain boundary orientation to the stress.[^R0416]

### Grain refinement in aluminides
- Dynamic recrystallisation developed through repeated isothermal forging at progressively low temperatures produces fine grains in aluminides.[^R0371]

# Equations
- Volume fraction of dynamically recrystallized phase: $f_{DRX} = 1 - \exp\left(-k_{DRX}\left(\frac{U-U_{DRX}}{U_{DRX}}\right)^{n_{DRX}}\right)$ for $U \geq U_{DRX}$, where $f_{DRX}$ is the DRX volume fraction, $U$ is the stored energy of cold work, $U_{DRX}$ is the threshold energy, and $k_{DRX}$ and $n_{DRX}$ are material parameters.[^R0338]

# Practical guidance
- Repeated isothermal forging at progressively low temperatures has been used to develop dynamic recrystallisation and fine grains in aluminides.[^R0371]

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)
- [dynamic recovery](/hardening_microstructure/dynamic-recovery.md)
- [stored energy of cold work](/hardening_microstructure/stored-energy-of-cold-work.md)
- [twinning](/hardening_microstructure/twinning.md)
- [dynamic necking](/formability_failure/dynamic-necking.md)
- [isothermal forging](/rate_temperature/isothermal-forging.md)
- [titanium aluminide](/hardening_microstructure/titanium-aluminide.md)
- [adiabatic shear band](/formability_failure/adiabatic-shear-band.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [pyramidal slip c+a](/plasticity/pyramidal-slip-c-a.md)

[^R0112]: Introduction (Chapter 1) (2004), p. 3
[^R0338]: An analysis of microstructural and thermal softening effects in dynamic necking inception (2015), p. 3, 6, 18, 19, 20
[^R0371]: Strain Hardening in Aerospace Alloys (2015), p. 17
[^R0374]: High strain rate properties of metals and alloys (2008), p. 18, 19
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 29, 30
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 6
[^R0419]: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy (1979), p. 5
