---
type: Property
title: stress triaxiality
description: Stress triaxiality is the ratio of hydrostatic (mean normal) stress to von Mises equivalent stress, and it is the main stress-state variable controlling void growth and ductile fracture strain.
tags:
- stress triaxiality
- ductile fracture
- void growth
- von Mises
- hydrostatic stress
- damage
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0057
  resource: /references/R0057.md
  title: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture
- id: R0058
  resource: /references/R0058.md
  title: Numerical analysis of failure in sheet metal forming with experimental validation
- id: R0095
  resource: /references/R0095.md
  title: On the distortion of yield surface under complex loading paths in sheet metal forming
- id: R0340
  resource: /references/R0340.md
  title: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique
- id: R0357
  resource: /references/R0357.md
  title: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0436
  resource: /references/R0436.md
  title: 'Hot stamping of boron steel sheets with tailored properties: A review'
- id: R0446
  resource: /references/R0446.md
  title: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components
- id: R0510
  resource: /references/R0510.md
  title: Hole Expansion Testing (AHSS Guidelines)
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Stress triaxiality T is the ratio of hydrostatic (mean normal) stress to von Mises equivalent stress [^R0017][^R0050][^R0407]. It governs void growth rate and ductile fracture strain, and it is widely used as the stress-state variable in phenomenological and micromechanical failure criteria [^R0050][^R0055]. In uniaxial tension it equals 1/3 until necking [^R0017][^R0340].

# Key facts

### Definition and stress-state range
- Triaxiality is computed as hydrostatic stress divided by von Mises equivalent stress [^R0017][^R0043].
- Under axisymmetric tension triaxiality ranges from -2/3 to infinity; in plane stress it is limited to about 1/3 to 2/3 in practice [^R0050][^R0050].
- Triaxiality is bounded for plane stress between -1/3 and 1/3, for plane strain between 0 and infinity, and for axisymmetric loading between -2/3 and infinity [^R0050].
- For equibiaxial tension triaxiality is 2/3, for uniaxial tension 1/3, and for pure shear 0 [^R0057].
- Sheet forming typically spans about 0.33 to 1.0 [^R0058][^R0407].
- In notched round bars triaxiality is about 0.6 to 2, and in plane strain near crack tips about 3-4 [^R0050]; near a crack tip in the plastic zone it is about 3, three times lower than the plane stress value in thin sheets [^R0050].
- Under the Levy-Mises flow rule for proportional plane stress, triaxiality depends on strain path slope beta through the square root of 1 + beta + beta squared [^R0550].

### Strain path and specimen effects
- In uniaxial tension triaxiality is 1/3 until necking and increases after necking [^R0017]; necking raised it to about 0.525 for coarse grained Ti and 0.55 for UFG Ti in FEM [^R0340].
- Triaxiality can be controlled experimentally by notch radius in tensile specimens [^R0017].
- In the Nakajima tests for DP600, triaxiality ranged from about 0.34 (narrow web) to 0.67 (wide web, near uniaxial tension) [^R0055].
- In IN718 LDH tests triaxiality varied from 0.33 to 0.67 depending on specimen width [^R0446].
- In tube expansion, average triaxiality at fracture was about 0.47 for conventional expansion but about 0.11 for incremental expansion, where instantaneous triaxiality oscillates between about -0.6 and 0.6 [^R0550][^R0550].
- Average triaxiality at fracture over a kinked strain path gives more accurate formability prediction than a single-path formula [^R0550].

### Void growth and fracture
- Void growth depends exponentially on triaxiality [^R0050]; growth rate is strongly controlled by it [^R0050][^R0017][^R0407].
- Fracture ductility is inversely proportional to triaxiality; high triaxiality gives low fracture strain [^R0017][^R0050].
- Plane strain fracture strains are much smaller than those from tensile or notched specimens [^R0050].
- Fracture strain of Usibor 1500 decreases from uniaxial to plane strain [^R0436].
- Lowering triaxiality by superimposed pressure retards void growth and increases fracture strain [^R0550].
- Equivalent strain to fracture is non-monotonic in triaxiality: shear governs negative triaxiality, void growth governs high triaxiality, and a combination governs in between [^R0407].
- Smaller triaxiality generally gives larger fracture elongation in tension [^R0340].
- The cutoff triaxiality of the damage law is T = 1/3, where net void growth is zero for a spheroidal void; void closure is predicted at T = 0 [^R0050].
- Void elongation without net growth occurs for triaxiality between 0.33 and 0.5 [^R0050].
- For DP980, fracture strain is characterised from about 0 (in-plane shear) to about 0.6-0.7 (notched and tension), with a cut-off below which ductile fracture is not predicted by the modified Mohr-Coulomb model [^R0055]; a micro-mechanism model with a cut-off near -1/3 is proposed to avoid unrealistically low cut-off values [^R0055].
- Critical void volume fraction depends strongly on triaxiality [^R0058].
- Increasing triaxiality reduces effective stress even at the same average stress, lowering plastic deformation at a sheared edge and minimising edge fracture [^R0510].
- In thin sheets, voids at the centre experience larger triaxiality and grow faster, lowering local fracture strain there [^R0050].
- The effect of initial void shape becomes unimportant at sufficiently high triaxiality [^R0050].
- Fracture initiation in tests is identified at the significant load drop in the load-displacement response [^R0407].

### Phase transformation (retained austenite)
- The fraction of new martensite increases with triaxiality at a given equivalent strain [^R0357].
- Retained austenite surrounded by ferrite experiences lower hydrostatic stress magnitude than austenite surrounded by martensite, so it is more stable in tension but transforms more in compression [^R0357].
- Transformation is fastest for strain paths in the first quadrant (biaxial stretching) and slowest in biaxial compression [^R0357].
- Hydrostatic stress is more heterogeneous across the microstructure than von Mises stress [^R0357].

### Experimental and characterisation notes
- Triaxiality is kept constant in RVE simulations using transverse and axial distributed loads with the Riks algorithm, with average T values of 0.33, 0.5, 1, 1.5 and 3 studied [^R0017].
- Ductile failure criteria are often formulated in the space of failure strain versus triaxiality [^R0055][^R0446].
- Fracture strain depends strongly on triaxiality, unlike forming limit diagrams expressed in major and minor strains [^R0055].
- Lode parameter and triaxiality together uniquely characterise stress states in plasticity and fracture tests [^R0043].
- Notched tensile and simple shear specimens are used to observe damage at different triaxiality ratios [^R0095].

# Equations
- Triaxiality: $T=\sigma_h/\sigma_{vM}$, where $\sigma_h=(\sigma_{11}+\sigma_{22}+\sigma_{33})/3$ is the hydrostatic stress and $\sigma_{vM}$ the von Mises equivalent stress [^R0017].
- Equivalent form: $T=\sigma_m/\sigma_{eq}=I_1/(3\sqrt{3}J_2)$, with $I_1$ the first stress invariant and $J_2$ the second deviatoric invariant [^R0050].
- Von Mises stress: $\Sigma_{eq}=\frac{1}{\sqrt{2}}\sqrt{(\Sigma_{11}-\Sigma_{22})^2+(\Sigma_{11}-\Sigma_{33})^2+(\Sigma_{33}-\Sigma_{22})^2}$ [^R0017].
- Transverse stress for target triaxiality in an RVE loaded axially: $\Sigma_{11}=\frac{3T-1}{3T+2}\Sigma_{22}$ [^R0017].
- Plane stress triaxiality with minor-to-major strain ratio $\alpha$: $\eta=\frac{1+\alpha}{3\sqrt{1+\alpha+\alpha^2}}$ [^R0446].
- Plane stress with strain-path slope $\beta$: $\eta=\frac{1+\beta}{\sqrt{3}\sqrt{1+\beta+\beta^2}}$ [^R0550].
- Hydrostatic pressure form: $\eta=-p/q$ with $p=-\tfrac{1}{3}\sigma_{ii}$ and $q=\sqrt{\tfrac{3}{2}S_{ij}S_{ij}}$ [^R0340].

# Practical guidance
- Calibrate ductile damage or failure models over the range of triaxialities relevant to the process, since sheet forming typically spans about 0.33 to 1.0 [^R0058][^R0407].
- Convert in-plane strains from Nakajima tests to triaxiality using numerical simulation of the test at the critical instant before applying triaxiality-based failure criteria [^R0055].
- Use an average triaxiality over the strain path when predicting fracture for kinked paths [^R0550].
- Increasing triaxiality (for example by a superimposed pressure or stiffer local constraint) reduces effective stress and plastic strain at the edge, delaying fracture [^R0510][^R0550].

# Related concepts

- [ductile fracture](/formability_failure/ductile-fracture.md)
- [lode parameter](/formability_failure/lode-parameter.md)
- [fracture locus](/formability_failure/fracture-locus.md)
- [void growth](/formability_failure/void-growth.md)
- [ductile damage](/formability_failure/ductile-damage.md)
- [void coalescence](/formability_failure/void-coalescence.md)
- [von mises equivalent stress](/plasticity/von-mises-equivalent-stress.md)
- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [strain path](/formability_failure/strain-path.md)
- [void nucleation and growth](/formability_failure/void-nucleation-and-growth.md)
- [von mises stress](/plasticity/von-mises-stress.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 29, 30, 49, 51, 77, 78, 84, 85, 98
[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 42
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 24, 25, 26, 33, 36, 37, 38, 51, 55, 56, 66, 68, 71, 74, 81, 131, 134
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 14, 40, 41, 133
[^R0057]: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture (2011), p. 3, 4
[^R0058]: Numerical analysis of failure in sheet metal forming with experimental validation (2001), p. 13, 16
[^R0095]: On the distortion of yield surface under complex loading paths in sheet metal forming (2014), p. 3
[^R0340]: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique (2021), p. 9, 10, 11
[^R0357]: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels (2023), p. 25, 30, 31, 35, 36, 37
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 136, 159, 321, 322
[^R0436]: Hot stamping of boron steel sheets with tailored properties: A review (2016), p. 7
[^R0446]: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components (2017), p. 12, 14
[^R0510]: Hole Expansion Testing (AHSS Guidelines) (2026), p. 10
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 38, 39, 56, 58, 59, 60, 98, 103
