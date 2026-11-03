---
type: Property
title: normal anisotropy
description: Normal anisotropy, quantified by the Lankford coefficient r (or R), is the ratio of in-plane width to thickness plastic strain in tension, governing resistance to thinning and deep drawability of sheet metal.
tags:
- normal anisotropy
- lankford coefficient
- deep drawing
- r value
- formability
- sheet metal
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0381
  resource: /references/R0381.md
  title: An Analysis of Wrinkling in the Swift Cup Test
- id: R0393
  resource: /references/R0393.md
  title: 'Factors Affecting on Springback in Sheet Metal Bending: A Review'
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Normal anisotropy is the ratio of in-plane width plastic strain to through-thickness plastic strain in a uniaxial tensile test, usually written as the Lankford coefficient r (or Hill's parameter R). It measures a sheet's resistance to thinning. An isotropic material has R = 1. [^R0381][^R0409]

# Key facts

### Effect on deep drawing and cup drawing
- Cup drawing limits are strongly influenced by the normal anisotropy r of the steel; a practical range for cold-rolled steels is one to two. [^R0455][^R0456]
- Increasing average r raises the limiting drawing ratio in cylindrical cup drawing with a flat-headed punch. [^R0455]
- High r-values promote deep drawability in many steels because they set the strength ratio between flange plane strain and wall uniaxial tension. [^R0409]
- Higher normal anisotropy above 1 means the sheet contracts more in width than in thickness, causing less thinning in deep drawing. [^R0317]
- Large R is desirable in deep drawing. [^R0455][^R0456]
- Steel and titanium alloys can develop high normal anisotropy and therefore perform better in deep drawing than Cu, Al alloys and brass. [^R0317]
- Low r combined with high n was reported to give the largest limiting drawing ratio gains in brass. [^R0456]
- Resistance to shrink flanging decreases markedly with increasing r in aluminum and copper sheets. [^R0455]

### Limitations of the r value
- The r value derived from uniaxial tension is not a sufficient index of anisotropy under different deformation modes; the X value (biaxial to uniaxial flow stress ratio) correlates better with formability. [^R0455]
- In nonferrous sheets with nearly equal r, the forming limit depends closely on n value across all forming geometries. [^R0455]

### Effect on yield locus and forming limit curve
- For materials with Lankford r greater than one, the yield locus becomes more elongated and the forming limit curve of the anisotropic sheet crosses the isotropic curve. [^R0455][^R0456]

### Effect on hemispherical and plane strain stretching
- In hemispherical punch stretching, a larger R increases the peak strain and decreases the pole strain, giving a less uniform distribution. [^R0455][^R0456]
- R has virtually no effect on strain distribution in plane strain punch stretching. [^R0455][^R0456]

### Effect on wrinkling and bending
- With a blankholder present, the critical displacement for wrinkling increases monotonically with R; without a blankholder it is virtually independent of R. [^R0381]
- Experiments by Naziri and Pearce showed the blankholder load needed to suppress wrinkling generally decreases as R increases. [^R0381]
- When normal anisotropy increases, the punch load slightly decreases in V-die bending. [^R0393]

### Measurement and temperature dependence
- The r-value is measured after straining to 20% elongation or uniform elongation, whichever is smaller, to follow convention. [^R0409]
- At room temperature, r-value in AZ31B increases in the transverse direction as sheet is annealed, and r falls toward isotropy as temperature rises to 250 C. [^R0409]

# Equations
- $R = \varepsilon_w^p / \varepsilon_t^p$: normal anisotropy from uniaxial tension, where $\varepsilon_w^p$ is plastic width strain in the sheet plane and $\varepsilon_t^p$ is plastic thickness strain. [^R0381]
- $r = \bar{\varepsilon}_w / \bar{\varepsilon}_t$: Lankford coefficient, ratio of width to thickness plastic strains in tension. [^R0409]
- $\bar{R} = (R_0 + R_{90} + 2R_{45})/4$: mean normal anisotropy from samples at 0, 45 and 90 degrees to the rolling direction. [^R0317]
- $r_{avg} = \frac{1}{4}(r_{RD} + 2r_{45} + r_{TD})$: average Lankford coefficient from RD, 45 degree and TD samples. [^R0409]
- $\Delta R = (R_0 + R_{90} - 2R_{45})/2$: planar anisotropy, the variation of R with orientation. [^R0317]

# Practical guidance
- Select sheet with high average r (large R) for deep drawing, since it thins less and strengthens the cup wall. [^R0455][^R0317]
- Keep in mind that r alone may not index formability across deformation modes; consider the X value and n value as well. [^R0455]
- With a blankholder, a larger R raises the critical wrinkling displacement; expect lower blankholder load needs as R increases. [^R0381]

# Related concepts

- [deep drawing](/process_design_simulation/deep-drawing.md)
- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)
- [yield locus](/plasticity/yield-locus.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [limiting draw ratio](/formability_failure/limiting-draw-ratio.md)
- [earing](/quality_defects/earing.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [punch load](/process_design_simulation/punch-load.md)
- [grain direction](/formability_failure/grain-direction.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [texture](/hardening_microstructure/texture.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 455, 458
[^R0381]: An Analysis of Wrinkling in the Swift Cup Test (1980), p. 2, 6
[^R0393]: Factors Affecting on Springback in Sheet Metal Bending: A Review (2014), p. 3
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 4, 8, 13, 14
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 22, 37, 39, 40, 66, 67, 225, 382, 383
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 22, 226, 382, 383
