---
type: Phenomenon
title: void nucleation
description: Formation of micro-voids at second-phase particles, inclusions or phase interfaces during plastic straining, the first step of ductile fracture.
tags:
- void nucleation
- ductile fracture
- particle decohesion
- particle cracking
- dual phase steel
- stress triaxiality
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0449
  resource: /references/R0449.md
  title: Shear Affected Zone (AHSS Application Guidelines)
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Void nucleation is the formation of micro-voids at second-phase particles, inclusions or phase interfaces as plastic straining proceeds, and it is the first step of ductile fracture. In dual phase steels, voids form at ferrite-martensite and ferrite-ferrite interfaces where triaxiality and strain incompatibility are high. The nucleated voids grow, merge and eventually produce cracks.

# Key facts

### Mechanisms
- Voids nucleate mainly by particle decohesion in a soft matrix such as pure aluminium, whereas particle cracking is favoured in a hard matrix such as structural aluminium alloys [^R0050]
- Under uniaxial tension, voids form by particle-matrix decohesion in a soft matrix and by particle cracking in a hard matrix [^R0050]
- Void nucleation by particle fracture is governed by the cleavage strength of particles, with clustering and particle size giving a distribution of nucleation strengths [^R0050]
- In DP steels voids nucleate by decohesion of the ferrite-martensite interface or by fracture of martensite islands [^R0449]
- Voids form at long ferrite-ferrite boundaries near martensite islands and at ferrite-martensite boundaries; local high triaxiality causes the latter [^R0017]
- Nucleation is observed at stresses an order of magnitude lower than the Griffith-type energy estimate, hinting at stress enhancement mechanisms [^R0050]

### Controlling factors
- The critical particle size for void nucleation in worked metals with usual dislocation densities is about 0.1 µm [^R0050]
- Increasing stress triaxiality favours decohesion over particle fracture because the ratio of particle to interface concentration factors decreases with triaxiality [^R0050]
- With increasing triaxiality, total void volume fraction increases considerably while nucleated voids distribute independently of triaxiality [^R0017]
- Void nucleation decreases with increasing matrix yield strength and matrix hardening exponent in decohesion, and increases with particle elongation and stiffness [^R0050]
- Intrinsic fracture loci accounting for void nucleation depend on the critical nucleation stress sigma_d [^R0050]
- Interfacial debonding may not be continuous: the interfacial stress concentration reaches its asymptote at strains below 0.05, so debonding not started early is unlikely to start later [^R0050]

### Phase effects in dual phase steel
- DP780 has more martensite and a larger strength difference between phases than CP800, giving lower nucleation strain and faster void nucleation, hence lower edge stretchability [^R0449]
- Bainite ductility restrains void initiation at high strains, which may improve sheared edge performance [^R0449]

### Consequences
- Plastic deformation from cutting and edge expansion forms micro-voids that grow and link into micro-cracks, which combine into the cracks that cause stamping fractures [^R0449]
- Ductile failure in dual-phase steel starts with nucleation of micro voids, which grow, merge and rupture the material [^R0017]
- Voids nucleate in ductile metals by void coalescence after growth, and the main dimples on fracture surfaces are traces of voids formed at second-phase particles or inclusions [^R0050]
- When void nucleation is concentrated over a narrow stress range, the number of voids nucleated can be several times the volume fraction of nucleating particles, requiring larger hardening rates to remain stable [^R0456]
- For a plane strain tension test with volume fraction of nucleation parameter K equal to 0.01, 0.05 and 0.10, the critical normalized hardening rate is 0.007, 0.10 and 0.40 respectively [^R0456]

# Equations
- Continuum nucleation criterion: $\sigma_I + \Sigma_m = \min(\sigma_d, \sigma_c)$, where $\sigma_I$ is the local maximum principal stress, $\Sigma_m$ the remote mean normal stress, $\sigma_d$ the interface strength and $\sigma_c$ the particle strength [^R0050]
- Beremin approximate nucleation criterion: $\Sigma_I + k(\Sigma_{eq}-\sigma_0) = \min(\sigma_d, \sigma_c)$, where $\Sigma_I$ is the remote maximum principal stress, $\Sigma_{eq}$ the equivalent stress, $\sigma_0$ the yield stress and $k$ a fitted constant [^R0050]

# Practical guidance
- Lower martensite fraction and smaller phase strength difference delay void nucleation and improve edge stretchability in DP steels, as indicated by the DP780 versus CP800 comparison [^R0449]
- Bainite content may be used to restrain void initiation at high strains and improve sheared edge performance [^R0449]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [void growth](/formability_failure/void-growth.md)
- [void coalescence](/formability_failure/void-coalescence.md)
- [ductile damage](/formability_failure/ductile-damage.md)
- [ductile fracture by void growth and coalescence](/formability_failure/ductile-fracture-by-void-growth-and-coalescence.md)
- [fracture locus](/formability_failure/fracture-locus.md)
- [ductile fracture](/formability_failure/ductile-fracture.md)
- [mnS inclusion anisotropy in fracture](/hardening_microstructure/mns-inclusion-anisotropy-in-fracture.md)
- [shear affected zone](/formability_failure/shear-affected-zone.md)
- [fracture initiation energy](/formability_failure/fracture-initiation-energy.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [gurson model](/formability_failure/gurson-model.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 68, 74
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 21, 31, 32, 41, 42, 44, 45, 46, 83, 110, 137
[^R0449]: Shear Affected Zone (AHSS Application Guidelines) (2021), p. 2
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 257, 258
