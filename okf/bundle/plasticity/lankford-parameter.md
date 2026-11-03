---
type: Property
title: lankford parameter
description: The Lankford parameter (R-value) is the ratio of in-plane (width) to through-thickness plastic strain in uniaxial tension, the key measure of sheet plastic anisotropy and formability.
tags:
- lankford parameter
- r-value
- plastic anisotropy
- sheet metal
- formability
- normal anisotropy
aliases:
- Lankford parameter
sources:
- id: R0065
  resource: /references/R0065.md
  title: Effect of Texture Components on the Lankford Parameters in Ferritic Stainless Steel Sheets
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
- id: R0398
  resource: /references/R0398.md
  title: Springback in High Strength Anisotropic Steel
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Lankford parameter, or R-value, is the ratio of in-plane (width) to through-thickness plastic strain measured in a uniaxial tensile test, often taken at an angle alpha to the rolling direction [^R0065][^R0131]. It quantifies the normal and planar anisotropy of a sheet and is a key measure of formability [^R0131][^R0065]. Lankford parameters are determined at uniform elongation before diffuse necking [^R0502].

# Key facts

### Definition and meaning
- R is the ratio of logarithmic width strain to logarithmic thickness strain from uniaxial tension; an isotropic material has R equal to 1 [^R0131].
- R(alpha) is defined as the ratio between in-plane and through-thickness strains in a tensile test at angle alpha to the rolling direction [^R0065].
- The r-value at angle theta is the ratio of width to thickness plastic strain rates under uniaxial loading at that angle to the rolling direction [^R0389].

### Anisotropy measures
- Average normal anisotropy is a weighted mean of R(0°), R(45°) and R(90°) with weights 1/4, 1/2 and 1/4; a high average R indicates good deep drawability [^R0065].
- Planar anisotropy is quantified by Delta R; a low absolute Delta R indicates low variation of R in the sheet plane [^R0065].
- In a ferritic stainless steel study, the HR sample had average R of 1.35 and Delta R of -0.70, while the AHB sample had average R of 1.62 and Delta R of 0.45, indicating better formability for AHB [^R0065].
- Room temperature R-values of alloy 2 range from 0.4 (0°) to 1.19 (45°), with a balanced biaxial R-value of 1.02 [^R0502].
- R-values of alloy 2 at 400°C are 0.60 (0°), 1.26 (45°) and 0.51 (90°); at 560°C they are 0.65 (0°), 1.32 (45°) and 0.63 (90°) [^R0502].
- For one studied steel the Lankford parameter was 0.724 at 0°, 0.903 at 45° and 1.107 at 90° to the rolling direction [^R0398].

### Magnesium modelling
- For rolled Mg plate in a crystal plasticity reference, R varies between about 2.5 and 3.2 depending on tensile angle to the rolling direction and is almost constant with strain [^R0131].
- Phenomenological models with strain-dependent parameters gave R values far from the reference and not constant with strain; R could even become negative, which is unusual [^R0131].
- The phenomenological yield model reproduced in-plane uniaxial yield stresses for Mg plates well but reproduced the strains (Lankford parameters) badly [^R0131].
- This suggests an internal variable other than equivalent plastic strain, or more than one variable, and a non-associated flow rule are needed [^R0131].

# Equations
- Lankford ratio: $R = \epsilon_w / \epsilon_t$, with $\epsilon_w = \ln(w_1/w_0)$ the logarithmic width strain and $\epsilon_t = \ln(t_1/t_0)$ the logarithmic thickness strain; $w$ and $t$ are width and thickness, subscripts 0 and 1 denote initial and current values [^R0131].
- Lankford coefficient at angle theta: $r_\theta = d\epsilon^p_{\theta+90} / d\epsilon^p_{33}$, where the numerator is plastic strain rate along theta+90 and the denominator is plastic strain rate through thickness [^R0389].
- Average normal anisotropy: $\bar{R} = \frac{1}{4}(R(0^\circ) + 2R(45^\circ) + R(90^\circ))$ [^R0065].
- Planar anisotropy: $\Delta R = \frac{1}{2}(R(0^\circ) - 2R(45^\circ) + R(90^\circ))$ [^R0065].

# Practical guidance
- Sheets for forming are desired to have high R values because they produce more plastic deformation in width than in thickness, which avoids sheet failure during forming [^R0131].
- A high average R value indicates good deep drawability, and a low absolute Delta R indicates low in-plane variation of R [^R0065].

# Related concepts

- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [anisotropy](/plasticity/anisotropy.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [texture component](/hardening_microstructure/texture-component.md)
- [deep drawability](/formability_failure/deep-drawability.md)
- [taylor model](/plasticity/taylor-model.md)
- [associated flow rule](/plasticity/associated-flow-rule.md)
- [earing](/quality_defects/earing.md)
- [volume constancy](/plasticity/volume-constancy.md)
- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [hill yield criterion](/plasticity/hill-yield-criterion.md)
- [CPB06ex2 yield criterion](/plasticity/cpb06ex2-yield-criterion.md)

[^R0065]: Effect of Texture Components on the Lankford Parameters in Ferritic Stainless Steel Sheets (2012), p. 1, 4, 5
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 76, 82, 83, 94
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 46, 50
[^R0398]: Springback in High Strength Anisotropic Steel (2000), p. 5
[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 4, 8, 9
