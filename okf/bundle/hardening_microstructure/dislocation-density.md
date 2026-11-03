---
type: Property
title: dislocation density
description: Dislocation density is a state variable giving the number (or line length) of dislocations per unit area (or volume), which controls hardening, flow stress, stored energy and recovery in crystal plasticity and metals.
tags:
- dislocation density
- crystal plasticity
- hardening
- state variable
- recovery
- x-ray diffraction
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0006
  resource: /references/R0006.md
  title: Microstructure Clones
- id: R0009
  resource: /references/R0009.md
  title: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
- id: R0109
  resource: /references/R0109.md
  title: Strengthening nanostructured metals through dynamic recovery
- id: R0110
  resource: /references/R0110.md
  title: Static Recovery of a Clad Aluminum Alloy After Cold Rolling
- id: R0112
  resource: /references/R0112.md
  title: Introduction (Chapter 1)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dislocation density is the amount of dislocation content per unit volume or area, reported either as dislocation line length per volume or as dislocations per unit area. In crystal plasticity models it is the principal state variable, stored per slip system and split into mobile and statistically stored (SSD) parts. It sets slip resistance, flow stress and stored energy, and it drives recovery and recrystallization.

# Key facts

### Modelling and state variables
- Mobile dislocation density is recorded per element and per increment for each of 24 slip systems in the MSC Marc output files [^R0003]
- The average dislocation density for an element is computed from the slip-system values at each increment; the plotted quantity is taken from a selected increment (increment 1000) [^R0003]
- Average GND/SSD dislocation density and average shear rate are recorded as state variables in the subroutine outputs [^R0003]
- In the BCC single-crystal model the single state variable governing yield is the dislocation density per slip system; mobile dislocation density and slip rates are computed from it [^R0003]
- Mobile dislocation density is set proportional to the square of the effective resolved shear stress (times a multiplier) and is zero when the effective stress is not positive, so only systems above their passing stress are active [^R0003]
- The forest-type coupling uses a ratio of SSD density to forest dislocation density (rho_f = projection matrix times rho_SSD) to set the mobile dislocation multiplier [^R0003]
- Dislocation-density based models describe dislocation kinetics including the Orowan law, Peierls barrier and thermally activated slip [^R0003]
- In physically based plasticity models the total dislocation density includes mobile and immobile dislocations, and its evolution is described by rate equations for annihilation, multiplication, immobilization and mobilization on each slip system [^R0006][^R0094]
- Initial dislocation density was 1.99e14 m^-2 for clone 1 and 2.39e14 m^-2 for clone 5 [^R0006]
- Dislocation density and misorientation increase as element size decreases in the RVE [^R0003]

### Hardening and flow stress
- Athermal flow stress scales with the square root of dislocation density [^R0003]
- Dislocation density rises with plastic deformation and controls flow stress [^R0403][^R0112]
- As dislocation density increases from about 10^11 m^-2 in the annealed state to about 10^16 m^-2 in heavily deformed metals, yield strength increases by up to 5-6 times and ductility decreases [^R0112]
- Dislocation density in most annealed metals rises from about 1e8 to about 1e10 lines/cm2 after small deformation and can reach about 1e14 lines/cm2 after heavy deformation [^R0403]
- Stored internal energy from cold work increases dislocation density [^R0403]
- Low strain hardening in Ti-6Al-4V is linked to the ultrafine beta grains acting as a lubricating layer between alpha grains, reducing flow stress [^R0009]
- Dislocation density of the beta phase increased more than its micro-strain, interpreted through the Hall-Petch relation for ultrafine beta grains [^R0009]
- Low strain rate deformation of nanostructured aluminum reduced dislocation density by about one order of magnitude, from 1.0e13 to 1.9e12 per m^2 in the reported table [^R0109]

### Recovery and stored energy
- Dislocation density derived from X-ray broadening is the most reliable measure and is the single microstructural parameter on which flow stress during recovery was found to depend [^R0110]
- Recovery of dislocation density correlates closely with the drop in Vickers hardness in both AA6XXX and the inter-alloy region [^R0110]
- The higher stored dislocation density in deformed AA6XXX gives a larger driving force and faster recovery than the inter-alloy region [^R0110]
- In the process chain example the accumulated plastic strain from cold rolling was used to estimate the dislocation density, which acts as the driving force in the annealing simulation [^R0094]
- Heating a strain hardened metal to about Tm/3 causes dislocation loss and rearrangement, giving lower strength and higher ductility [^R0112]
- For aluminium the energy per atomic length of dislocation line is about 3.3 eV, using shear modulus 2.8e10 N/m2, Burgers vector 2.9e-11 m and outer cut-off radius 1e5 b [^R0110]

### Measurement
- X-ray diffraction is considered the most reliable method for determining dislocation density [^R0110]
- Dislocation length per unit volume is estimated from X-ray line broadening via microstrain and crystallite size [^R0110][^R0109]
- In the modified Williamson-Hall plot the slope is proportional to the square root of dislocation density, using a contrast-factor-corrected scattering vector [^R0110]
- Dislocation density derived from X-ray broadening correlates closely with micro-hardness changes during recovery [^R0110]
- Dislocation density (lines/cm2) is measured as etch pits per area of the etched sample [^R0403]

# Equations
- Average dislocation density of element e: $\bar{\rho}_e=\frac{1}{N_s}\sum_{\alpha=1}^{N_s}\rho_{\alpha,e}$, where $\rho_{\alpha,e}$ is the mobile dislocation density on slip system $\alpha$ and $N_s=24$ is the number of slip systems. The script as written sums rather than averages, so the sum is what is stored [^R0003]
- Forest dislocation density on slip system $\alpha$: $\rho^f_\alpha=\sum_{\beta=1}^{24}(1-\boldsymbol{n}^\alpha\cdot\boldsymbol{n}^\beta)\rho_\beta$, where $\rho_\beta$ is the density on system $\beta$ and $\boldsymbol{n}$ are slip plane normals [^R0003]
- Athermal flow stress: $\tau_\mu^\alpha=c_1 G b\sqrt{\rho_\alpha}$, where $c_1$ is a geometric factor, $G$ the shear modulus, $b$ the Burgers vector and $\rho_\alpha$ the dislocation density [^R0003]
- Rate of dislocation density change on slip system $\alpha$: $\dot{\rho}^\alpha=\left(\kappa_1\sum_{\beta=1}^{N}\sqrt{\rho^\beta}-\kappa_2\rho^\alpha\right)\dot{\gamma}^\alpha$, where $\kappa_1$ is the generation constant (2.2e8 m^-1), $\kappa_2$ the annihilation constant (9), and $\dot{\gamma}^\alpha$ the slip rate [^R0006]
- Dislocation density estimate from broadening: $\rho = \frac{2\sqrt{3}\sqrt{\mu^{2}}}{D\,b}$, where $\mu$ is microstrain, $D$ crystallite size and $b$ Burgers vector [^R0109]
- Modified Williamson-Hall relation: $\Delta K \approx \frac{0.9}{D} + \frac{M^2 b^2 \rho}{2}K^2 C$, where $M$ is an outer cut-off constant (2 to 3), $b$ the Burgers vector magnitude, $\rho$ the dislocation density, $C$ the contrast factor and $D$ the grain size (source text partially garbled) [^R0110]
- Stored energy per unit volume: $E_s = 0.5\rho G b^2$, where $\rho$ is dislocation density, $G$ the shear modulus and $b$ the Burgers vector magnitude [^R0112]
- Self energy per unit length of a screw dislocation: $E_{screw} = \frac{\mu b^2}{4\pi}\ln\frac{R}{b}$, where $\mu$ is the shear modulus, $b$ the Burgers vector and $R$ the outer cut-off radius [^R0110]
- Dislocation density: $\rho_D = \frac{\text{Number of dislocations}}{\text{Area}}$, with $\rho_D$ in lines/cm2 [^R0403]

# Practical guidance
- Use X-ray diffraction as the preferred method for determining dislocation density [^R0110]
- Recovery of dislocation density can be tracked with hardness as a proxy for mechanical recovery [^R0110]

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [x-ray peak broadening](/testing_characterisation/x-ray-peak-broadening.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [orowan equation](/plasticity/orowan-equation.md)
- [static recovery](/hardening_microstructure/static-recovery.md)
- [recovery](/hardening_microstructure/recovery.md)
- [stored energy](/hardening_microstructure/stored-energy.md)
- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [dislocation density based hardening](/hardening_microstructure/dislocation-density-based-hardening.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [peierls stress](/plasticity/peierls-stress.md)
- [slip system hardening](/hardening_microstructure/slip-system-hardening.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 31, 34, 40, 41, 137, 164, 172, 173, 176, 243, 244, 245
[^R0006]: Microstructure Clones (2025), p. 12, 13
[^R0009]: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation (2022), p. 5, 7
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 6, 10, 11
[^R0109]: Strengthening nanostructured metals through dynamic recovery (2025), p. 5, 6
[^R0110]: Static Recovery of a Clad Aluminum Alloy After Cold Rolling (2011), p. 34, 35, 37, 38, 91, 92, 118, 128, 129
[^R0112]: Introduction (Chapter 1) (2004), p. 4, 10
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 73
