---
type: Property
title: planar anisotropy
description: Planar anisotropy is the variation of sheet plastic properties and flow behaviour with direction in the sheet plane, which causes earing and nonuniform thickness in deep drawing.
tags:
- sheet metal
- anisotropy
- planar anisotropy
- r-value
- earing
- deep drawing
sources:
- id: R0030
  resource: /references/R0030.md
  title: Comments on Anisotropic Yield Criteria
- id: R0126
  resource: /references/R0126.md
  title: A plane stress anisotropic plastic flow theory for orthotropic sheet metals
- id: R0382
  resource: /references/R0382.md
  title: Finite Element Analysis of the Wrinkling Behavior in the Elliptical Cup Deep Drawing Process
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0500
  resource: /references/R0500.md
  title: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function
- id: R0556
  resource: /references/R0556.md
  title: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Planar anisotropy is the variation of sheet material properties, such as flow stress, yield stress and plastic strain ratio (R or r value), with direction in the plane of the sheet. It is commonly linked to rolling texture and processing history. Planar isotropy means the properties are the same in all in-plane directions. [^R0030][^R0126][^R0500]

# Key facts

### Forming consequences
- In deep drawing, planar anisotropy leads to earing in the flange and a nonuniform thickness distribution in the finished component. [^R0455][^R0456]
- Planar anisotropy strongly affects the thickness strain distribution in a cylindrical cup drawn with a flat-headed punch; the more anisotropic aluminium showed greater thickness variation than brass. [^R0455][^R0456]
- Nonuniform thickness from planar anisotropy appears to affect the onset of instability such as necking in bore expanding and wrinkling in flange drawing. [^R0455][^R0456]
- With large planar anisotropy, sheet orientation relative to the die matters and circular parts show earing. [^R0556]
- Large planar anisotropy causes asymmetric forming and earing in circular deep-drawn cups; a low value minimises earing. [^R0412]
- Reduced planar anisotropy of rolled sheet enhances forming under the straining conditions required for sheet thinning and reduces earing propensity. [^R0416]

### Stress-state dependence
- The directional dependence of yield stress changes with stress state, so planar anisotropy from uniaxial tensile tests offers only limited information. [^R0455][^R0456]
- Uniaxial tension in the X-direction and uniaxial compression in the Y-direction correspond to different stress-state angles. [^R0455]
- Yield stresses calculated with the stated assumption agree satisfactorily with observed yield data for planar anisotropic sheet under various stress states. [^R0455]

### Modelling and characterisation
- With planar isotropy the 1 and 2 axes may be oriented in any direction in the sheet, so shear-stress terms are not necessary. [^R0030]
- Assuming planar isotropy for a material that is in fact anisotropic introduces errors that are likely larger than those from assuming principal stress and strain axes coincide. [^R0030]
- Strongly textured aluminium sheets such as AA6022-T4 and AA2090-T3 need seven uniaxial tension tests to capture their directional dependence of flow stress and strain ratio, while AA2036-T4 is nearly planar isotropic. [^R0126]
- Initial anisotropy from rolling and heat treatment dominates; plastic strain during sheet forming is moderate and the change of anisotropy is usually small enough to be neglected, allowing anisotropic yield functions with isotropic hardening. [^R0500]
- Rolling produces orthotropic symmetry, which can be destroyed by deformation-induced anisotropy when material and deformation axes are not aligned. [^R0500]
- Planar anisotropy is indicated by differences between R0, R45 and R90 and is commonly described by a planar anisotropy parameter that is usually positive in steels. [^R0556]
- Conventional magnesium alloy sheets exhibit r-values between 2 and 4. [^R0416]
- Normal anisotropy of sheet has been modelled with Hill's quadratic yield criterion and normal anisotropic coefficient R, for example for an Al 6111-T4 sheet (0.9144 mm thick, yield stress 185.92 MPa, E = 69 GPa, Poisson ratio 0.33). [^R0382]

# Equations
- Planar anisotropy parameter from R-values at 0, 45 and 90 degrees to the rolling direction: $\Delta R=\frac{R_0+R_{90}-2R_{45}}{2}$, where $R_0$, $R_{45}$, $R_{90}$ are Lankford values at 0, 45 and 90 degrees; valid for these three directions only. [^R0412][^R0556]
- Same form for r-values: $\Delta r=\frac{r_0+r_{90}-2r_{45}}{2}$, where $r_0$, $r_{45}$, $r_{90}$ are r-values at 0, 45 and 90 degrees to the rolling direction. [^R0416]
- Hill's normal anisotropic effective stress is a quadratic function of the stress components with anisotropic coefficient $R$; the full expression is not legible in the source and should be taken from Hill (1948). [^R0382]

# Related concepts

- [earing](/quality_defects/earing.md)
- [r-value](/plasticity/r-value.md)
- [plastic strain ratio](/plasticity/anisotropy-coefficient-r.md)
- [normal plastic anisotropy ratio](/plasticity/normal-plastic-anisotropy-ratio.md)
- [thickness strain](/formability_failure/thickness-strain.md)
- [hill 1979 yield criterion](/plasticity/hill-1979-yield-criterion.md)
- [anisotropic yield criterion](/plasticity/anisotropic-yield-criterion.md)
- [strain ratio](/plasticity/strain-ratio.md)
- [hill's quadratic anisotropic yield theory](/plasticity/hill-s-quadratic-anisotropic-yield-theory.md)
- [anisotropic plastic flow potential](/plasticity/anisotropic-plastic-flow-potential.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0030]: Comments on Anisotropic Yield Criteria (1985), p. 2, 3
[^R0126]: A plane stress anisotropic plastic flow theory for orthotropic sheet metals (2006), p. 2, 21
[^R0382]: Finite Element Analysis of the Wrinkling Behavior in the Elliptical Cup Deep Drawing Process (2000), p. 5, 9
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 23, 27, 28
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 8, 12
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 70, 71, 108
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 70, 71, 108
[^R0500]: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function (2006), p. 2
[^R0556]: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 9, 11
