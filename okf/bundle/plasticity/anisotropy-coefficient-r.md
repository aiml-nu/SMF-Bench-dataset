---
type: Property
title: plastic strain ratio
description: The Lankford anisotropy coefficient r (also R) is the ratio of true width strain to true thickness strain in a uniaxial tensile test, measuring a sheet's resistance to thinning and its normal and planar anisotropy.
tags:
- lankford r-value
- anisotropy
- sheet metal
- plastic strain ratio
- drawability
- earing
aliases:
- anisotropy coefficient R
sources:
- id: R0106
  resource: /references/R0106.md
  title: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal
- id: R0126
  resource: /references/R0126.md
  title: A plane stress anisotropic plastic flow theory for orthotropic sheet metals
- id: R0144
  resource: /references/R0144.md
  title: Sheet Metal Working (Metal Forming Unit 4.1)
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0415
  resource: /references/R0415.md
  title: Forming of Nickel and Cobalt Sheet Alloys
- id: R0505
  resource: /references/R0505.md
  title: ISO 10113:2020 Metallic materials — Sheet and strip — Determination of plastic strain ratio
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The anisotropy coefficient r, also written R and known as the Lankford coefficient, is the ratio of true plastic width strain to true plastic thickness strain in a uniaxial tensile test piece. It characterises the resistance of sheet metal to thinning and its normal anisotropy, and it is used in anisotropic yield models. A value of 1 indicates isotropic behaviour.

# Key facts

### Definition and measurement
- r is the ratio of true width strain to true thickness strain, measured from a tensile specimen where both strains must be obtained [^R0412][^R0505]
- The test is stopped at about 15 percent strain, and true width and thickness strains are computed from the measured dimensions [^R0412]
- An alternative method uses four indents spaced 20 mm apart in the gauge area, deformed to about 20 percent of gauge length, measuring ln(G_i/G), ln(W_i/W) and ln(T_i/T) [^R0412]
- Thickness is hard to measure on thin sheet, so r is computed from length changes using volume constancy up to the plastic extension at maximum force (Ag) [^R0505][^R0144]
- The single-point definition is valid only where plastic strain is homogeneous [^R0505]
- For materials that change phase during plastic deformation, constant volume cannot be assumed and the procedure must be agreed between the parties [^R0505]
- r depends on specimen orientation relative to the rolling direction and on strain, so it is written with subscripts such as r45/20 [^R0505]
- Uniaxial values at 0, 45 and 90 degrees to the rolling direction (R0, R45, R90) are the standard data for determining anisotropic parameters [^R0126]
- r is determined per ASTM E517 [^R0106]

### Interpretation
- r equal to 1 indicates isotropic behaviour [^R0412][^R0415]
- r greater than 1 means better resistance to thinning and better deep drawability [^R0412][^R0415][^R0144]
- r less than 1 means the sheet thins more readily [^R0412]
- r greater than 1 is described as the sheet being stronger in the thickness direction than in the plane of the sheet [^R0412]
- A high r-value resists localised necking in the thickness direction and indicates high deep drawability [^R0415]
- Planar anisotropy causes uneven metal flow and earing of drawn cups; planar anisotropy equals 0 for an isotropic material [^R0415]
- A larger average r is better for resistance to thinning and deeper components, and delta r should be small to avoid earing [^R0412]
- A steel sheet example gave R = 1.88, indicating anisotropy and good resistance to thinning [^R0412]
- Increasing r generally raises FLD0 when a Hill-type anisotropic yield function is used, but the trend depends on the yield function chosen; Von Mises assumes r equal to 1 [^R0412]
- The r-value is used in Hill-type criteria to account for texture [^R0106]
- Directional plastic strain ratios are needed to calibrate the plastic potential in non-associated models [^R0324]
- Experimental biaxial and plastic shear strain ratios are needed for accurate evaluation of orthotropic flow models [^R0126]

### Origin and related quantities
- Rolling and rerolling align grains and create anisotropy; recrystallisation during annealing tends to restore isotropy [^R0415]
- Under equal biaxial tension, the plastic strain ratio X0 is the ratio of the second to the first principal plastic strain rate [^R0126]
- For transverse anisotropy of tubes, with the circumferential direction as reference, anisotropy is captured by a single coefficient R, with R = 1 isotropic [^R0406]
- For a welded tube, the best agreement with pressure-radial displacement data was obtained with R of about 0.976 rather than 1 [^R0406]

# Equations
- Plastic strain ratio: $r = \varepsilon_w / \varepsilon_t$, where $\varepsilon_w$ is true (plastic) width strain and $\varepsilon_t$ is true (plastic) thickness strain [^R0412][^R0505]
- Width-length form from uniaxial test: $R = \ln(w_o/w)/\ln(h_o/h)$, where $w_o$, $w$ are initial and final width and $h_o$, $h$ are initial and final thickness [^R0144]
- Equal biaxial plastic strain ratio: $X_0 = \dot{e}_2^0/\dot{e}_1^0$, the ratio of principal plastic strain rates under equal biaxial loading [^R0126]
- Estimate when no biaxial ratio is measured: $X_0 = (1+R_0)/(1+R_{90})$, using uniaxial R-values at 0 and 90 degrees to the rolling direction [^R0126]
- Average r-value: $\bar{r} = (r_L + 2r_D + r_T)/4$, from tests in longitudinal, diagonal and transverse orientations [^R0415]
- Planar anisotropy: $\Delta r = (r_L + r_T - 2r_D)/2$, the variation of r in the plane of the sheet [^R0415]

# Practical guidance
- Use a larger average r for greater resistance to thinning and deeper components, and keep delta r small to avoid earing [^R0412]
- Measure r at 0, 45 and 90 degrees to the rolling direction to obtain the standard anisotropy data [^R0126]
- Where no biaxial strain ratio is measured, estimate X0 from (1+R0)/(1+R90) [^R0126]
- Compute r from length changes when thickness is hard to measure [^R0144][^R0505]

# Related concepts

- [earing](/quality_defects/earing.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [planar anisotropy](/plasticity/planar-anisotropy.md)
- [anisotropy](/plasticity/anisotropy.md)
- [uniaxial tensile test](/testing_characterisation/uniaxial-tensile-test.md)
- [hill yield criterion](/plasticity/hill-yield-criterion.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [anisotropic plasticity](/plasticity/anisotropic-plasticity.md)
- [anomalous flow behavior](/plasticity/anomalous-flow-behavior.md)
- [equal biaxial tension](/testing_characterisation/equal-biaxial-tension.md)
- [hill's quadratic anisotropic yield theory](/plasticity/hill-s-quadratic-anisotropic-yield-theory.md)
- [limiting draw ratio](/formability_failure/limiting-draw-ratio.md)

[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 6, 7
[^R0126]: A plane stress anisotropic plastic flow theory for orthotropic sheet metals (2006), p. 9, 10, 25, 36
[^R0144]: Sheet Metal Working (Metal Forming Unit 4.1) (), p. 46
[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 3
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 17, 21
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 22, 23, 28, 29, 31, 32, 35, 39, 153, 154, 168, 169, 235, 236
[^R0415]: Forming of Nickel and Cobalt Sheet Alloys (2006), p. 4
[^R0505]: ISO 10113:2020 Metallic materials — Sheet and strip — Determination of plastic strain ratio (2020), p. 2
