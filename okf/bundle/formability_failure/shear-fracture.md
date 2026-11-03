---
type: Defect
title: shear fracture
description: Shear fracture is failure along a plane inclined through the sheet, seen in AHSS at sharp die radii, in Ti under tension, and in Inconel 718 under biaxial deformation.
tags:
- shear fracture
- ahss
- fracture angle
- thermally assisted localization
- forming limit
- ti
sources:
- id: R0053
  resource: /references/R0053.md
  title: Finite Element and Analytical Study of Plane Strain Draw-Bend Failure of Advanced High Strength Steels
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0340
  resource: /references/R0340.md
  title: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique
- id: R0446
  resource: /references/R0446.md
  title: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Shear fracture is sheet metal failure along a plane inclined to the tensile axis or through the thickness, governed by combined normal and shear stress. In advanced high strength steels it occurs at sharp die radii during bending under tension and is not reliably predicted by standard forming limit diagrams [^R0053][^R0340]. The fracture angle depends on the material ratio of critical shear to normal fracture stress [^R0340].

# Key facts

### Fracture angle
- Ultrafine-grained Ti fractured at about 60 degrees to the tensile axis, while coarse-grained Ti fractured normally at 90 degrees [^R0340].
- Without necking, the final fracture angle is close to 45 degrees, and necking raises it above 45 degrees [^R0340].
- In IN718 sheets under tension-compression and tension-tension, shear fracture across the thickness was mostly observed at about 45 degrees to the normal surface [^R0446].

### Material parameter
- The fracture mode factor alpha equals tau0 over sigma0. Alpha was 0.71 for coarse-grained Ti and 0.45 for UFG Ti, and a smaller alpha gives a smaller shear fracture angle [^R0340].

### AHSS mechanism and occurrence
- Shear fracture in AHSS occurs at sharp die corner radii where the sheet undergoes bending and unbending under tension [^R0053].
- The authors attribute shear fracture of AHSS, at least in the rolling direction, to thermally assisted plastic localization driven by deformation heating and strain rate sensitivity, rather than only to void growth [^R0053][^R0055].
- Shear fracture of AHSS can be predicted with a thermo-mechanical finite element model using a constitutive model that includes temperature and strain rate [^R0055].
- In the draw-bend test, fracture occurs toward the front leg of the specimen when the back grip moves at a fixed speed ratio to the front grip [^R0055].

# Equations
- Normal and shear stress on a plane at angle $\theta$ to the tensile axis under tensile stress $\sigma_T$: $\sigma_n=\sigma_T\sin^2\theta$ and $\tau_s=\sigma_T\sin\theta\cos\theta$, where $\sigma_n$ is normal stress, $\tau_s$ is shear stress, and $\theta$ is the plane angle [^R0340].
- Unified tensile fracture criterion: $\left(\frac{\sigma_n}{\sigma_0}\right)^2+\left(\frac{\tau_n}{\tau_0}\right)^2=1$, where $\sigma_0$ is the critical normal fracture stress and $\tau_0$ is the critical shear fracture stress [^R0340].

# Practical guidance
- Standard forming simulation and forming limit diagrams may not reliably predict AHSS shear fracture; a thermo-mechanical finite element model with temperature- and strain-rate-dependent constitutive behaviour was proposed for prediction [^R0053][^R0055].

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [thermally-assisted localization](/rate_temperature/thermally-assisted-localization.md)
- [draw-bend fracture test](/testing_characterisation/draw-bend-fracture-test.md)
- [ductile fracture](/formability_failure/ductile-fracture.md)
- [advanced high strength steel](/hardening_microstructure/advanced-high-strength-steel.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [failure criterion](/formability_failure/failure-criterion.md)
- [micro shear band](/formability_failure/micro-shear-band.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)

[^R0053]: Finite Element and Analytical Study of Plane Strain Draw-Bend Failure of Advanced High Strength Steels (2010), p. 1
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 106, 111
[^R0340]: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique (2021), p. 13, 16, 17
[^R0446]: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components (2017), p. 17
