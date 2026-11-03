---
type: Material
title: ferrite
description: Body-centred cubic iron phase that is the stable form of pure iron at room temperature and the soft, ductile matrix of dual-phase and ferrite-pearlite steels.
tags:
- ferrite
- bcc iron
- dual-phase steel
- crystal plasticity
- yield drop
- grain size
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0417
  resource: /references/R0417.md
  title: Yield-Point Phenomenon and Plastic Bands in Ferrite–Pearlite Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Ferrite is the body-centred cubic (BCC) iron phase, the stable form of pure iron at room temperature. It is a relatively soft, ductile low-carbon phase that forms the matrix of dual-phase steel and of ferrite-pearlite steels [^R0003][^R0017]. It transforms to austenite at about 912 C [^R0003].

# Key facts
### Structure and stability
- BCC ferrite is the stable form of pure iron at room temperature and forms the matrix in dual-phase steel [^R0003].
- Ferrite transforms to the FCC austenite phase at about 912 C [^R0003].

### Mechanical behaviour
- Ferrite is a relatively soft phase whose strength is enhanced by the presence of hard martensite [^R0003].
- Ferrite yields first in uniaxial tension because its yield strength is lower than that of martensite [^R0017].
- Ferrite is reported to display a high level of anisotropy in its mechanical response compared with martensite [^R0003].
- Carbon content has negligible effect on ferrite flow because ferrite contains little carbon; dislocations accumulating at grain boundaries drive its hardening [^R0017].
- Ferrite hardening follows a Voce stage-III law followed by constant stage-IV hardening, which avoids the overestimated stress response of Swift-type laws at large strain [^R0017].

### Elasticity and modelling
- Ferrite is assumed to have cubic elastic anisotropy; its elastic constants C11, C12, C44 vary with temperature [^R0003].
- The soft BCC matrix is modelled with rate-dependent crystal plasticity and cubic elastic anisotropy [^R0003].

### Grain size and yield behaviour
- Average polycrystalline ferrite grain sizes were 30, 18, 9, and 4 µm for the 0.05C, 0.10C, 0.16C, and 0.3C steels, respectively, decreasing as carbon increases [^R0417].
- Smaller ferrite grain size generally favors the occurrence of a yield drop [^R0417].

# Equations
- Shear modulus from cubic elastic constants: $G=\sqrt{(C_{11}-C_{12})C_{44}/2}$, where $C_{11}, C_{12}, C_{44}$ are cubic elastic constants [^R0003].
- Poisson ratio: $\nu=\frac{C_{12}}{C_{11}+C_{12}}$, where $C_{12}$ and $C_{11}$ are elastic constants [^R0003].
- Ferrite flow stress in stage III: $\sigma_{y,f} = \sigma_{y0,f} + \frac{\theta_f}{\beta}(1-\exp(-\beta\varepsilon_P))$, where $\sigma_{y0,f}$ is the initial yield stress, $\theta_f$ the initial hardening rate, $\beta$ the dynamic recovery coefficient and $\varepsilon_P$ the plastic strain [^R0017].

# Related concepts

- [martensite](/hardening_microstructure/martensite.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [austenite](/hardening_microstructure/austenite.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [ferrite grain size](/hardening_microstructure/ferrite-grain-size.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [J2 plasticity](/plasticity/j2-plasticity.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [pearlite](/hardening_microstructure/pearlite.md)
- [yield point](/plasticity/yield-point.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 23, 24, 28, 33, 45, 46
[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 15, 16, 21
[^R0417]: Yield-Point Phenomenon and Plastic Bands in Ferrite–Pearlite Steels (2022), p. 4, 5
