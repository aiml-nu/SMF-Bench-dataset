---
type: Property
title: texture
description: Texture is the preferred crystallographic orientation of grains in a polycrystal, which controls anisotropy and evolves during deformation, rolling and annealing.
tags:
- texture
- anisotropy
- orientation distribution
- rolling
- magnesium
- forming limits
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0063
  resource: /references/R0063.md
  title: Another perspective on elastic and plastic anisotropy of textured metals
- id: R0064
  resource: /references/R0064.md
  title: 'Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation'
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0105
  resource: /references/R0105.md
  title: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor
- id: R0111
  resource: /references/R0111.md
  title: Deformation Microstructure and Recovery
- id: R0122
  resource: /references/R0122.md
  title: Through-Thickness Stresses in Automotive Sheet Metal after Plane Strain Channel Draw
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0275
  resource: /references/R0275.md
  title: Strain path dependence of flow curves
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
- id: R0356
  resource: /references/R0356.md
  title: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy
- id: R0375
  resource: /references/R0375.md
  title: Deformation Twinning and High Strain Rate Deformation of HCP Metals - Paper Reviews
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Texture is the preferred crystallographic orientation of grains in a polycrystal, in contrast to a random orientation distribution. It arises mainly from manufacturing processes such as rolling, drawing or extrusion, and from grain rotation during deformation. It governs directional elastic and plastic properties, and it evolves with further deformation and annealing.[^R0100][^R0063][^R0064][^R0416]

# Key facts

### Origin and evolution
- Initial anisotropy arises mainly from manufacturing processes such as rolling, drawing or extrusion, which induce texture evolution.[^R0100]
- Deformation texture forms by grain rotation, which depends on the orientation of slip planes relative to the loading direction.[^R0064]
- An angle of about 45 degrees between loading direction and slip planes, where shear stress is maximum, is most favourable for plastic deformation, so grains rotate to facilitate deformation.[^R0064]
- During deformation, grains are reshaped, crystals reoriented and slip systems preferentially aligned, producing texture-induced anisotropy.[^R0063]
- Texture evolves more rapidly in hcp magnesium than in fcc and bcc metals because of low crystal symmetry and high plastic anisotropy.[^R0409]
- Biaxial deformation can increase the intensity of textural components several-fold, as reported for stainless steels.[^R0290]
- Texture components can become unstable under deformation, and their behaviour can be captured with physically based models.[^R0094]
- Mechanically induced non-uniform texture from partial unrolling reduces plastic flow in transition regions compared with a model ignoring texture evolution.[^R0105]

### Anisotropy and properties
- Textured polycrystals exhibit both elastic and plastic anisotropy; in rolled sheets properties are typically measured along rolling, transverse and 45 degree directions.[^R0063]
- For large offset yield definitions, texture dominates the yield locus shape, while microstructural cell substructure dominates at small offsets.[^R0100]
- Texture and grain orientation cause anisotropic yield behaviour in rolled sheets and extruded profiles.[^R0100]
- Anisotropy in polycrystals develops from the cumulative effect of loading grains that share the same orientation relative to the loading direction.[^R0105]
- Texture strongly influences anisotropy, yield locus and forming behaviour of aluminum sheet.[^R0416]
- Texture may also contribute to the slight upward curvature of quasi-static stress-strain curves of titanium.[^R0375]
- Different textures and dislocation microstructures developing in uniaxial and torsion deformation contribute to differing flow curves.[^R0275]
- Crystallographic texture is considered the main microstructural factor explaining plastic anisotropy in the adaptive multiscale model.[^R0407]

### Forming limits
- Crystallographic texture strongly affects forming limit diagrams and macroscopic anisotropy of polycrystalline sheet.[^R0406]
- Cube texture increases limit strains in the biaxial stretching range, whereas brass and Goss texture reduce them; at 45 degrees to rolling direction cube texture also increases the plane-strain limit.[^R0055]

### Hexagonal metals (magnesium, titanium)
- Texture has an important effect on twinning in low symmetry materials such as HCP metals.[^R0375]
- In Mg rolled plates, c-axes lie approximately parallel to the plate thickness, with a higher deviation in rolling than transverse direction.[^R0131]
- Extruded Mg rod textures show c-axes oriented in the radial direction, giving strong preferred orientation.[^R0131]
- Small changes in rolled plate texture reduce tension-compression asymmetry at small strains but do not substantially improve ductility or ultimate tensile stress.[^R0131]
- AZ31B sheet has basal poles aligned with the normal direction, tilted about 7-8 degrees toward the rolling direction.[^R0409]
- Annealing at 345 C changes the double basal peak into a single fiber texture with greater spread toward RD than TD.[^R0409]
- In magnesium, the basal plane rapidly aligns parallel to the primary material flow direction during rolling, and mechanical twinning at room temperature involves only c-axis deformation modes.[^R0416]

### FCC metals
- Cold-rolled FCC metals develop alpha fibre (<110>//ND, Goss to Brass) and beta fibre (Brass to Copper) textures.[^R0406]
- The fcc rolling texture (copper, brass, S components) is the reference for texture comparison.[^R0356]

### Recovery and characterisation
- Recovery shows a strong orientation (texture) dependence because it is linked to the deformation microstructure.[^R0111]
- Reduced texture models represent the texture as a few ideal components (e.g. Goss, Brass, Cube), each with a scatter and volume fraction, but may not reliably predict final texture when components become unstable.[^R0407]
- Texture is quantified by pole figures and orientation distribution functions (ODFs); random texture indicates no preferred orientation, while a pronounced texture shows preferred orientation.[^R0416][^R0003]
- A texture index close to 1 represents random orientation; the texture index of a reference sample was 2.90 compared with 1.99 for a sample with higher processing dose.[^R0356]
- Texture was measured at 25 % and 100 % draw bead penetration, and intermediate levels were estimated by linear interpolation of the orientation distribution function.[^R0122]
- Texture was analysed by tracking grain orientations via misorientation pole figures under tensile straining, using Euler angles.[^R0003]

# Equations
- Texture index: $t = -\oint f(g)^2\,dg$, where $t$ is the texture index, $f(g)$ is the orientation density function and $g$ denotes orientation space; values near 1 indicate random texture.[^R0356]

# Practical guidance
- Close texture control is needed during thermomechanical processing of aluminum sheet.[^R0416]
- Texture analysis of initial and pre-deformed states is proposed to explain yield behaviour in CP-Cu, wrought SS316L and LPBF SS316L.[^R0100][^R0105]

# Related concepts

- [anisotropy](/plasticity/anisotropy.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [electron backscatter diffraction](/testing_characterisation/electron-backscatter-diffraction.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [yield surface](/plasticity/yield-surface.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [crystal orientation](/testing_characterisation/crystal-orientation.md)
- [pole figure](/testing_characterisation/pole-figure.md)
- [crystal plasticity finite element model](/process_design_simulation/crystal-plasticity-finite-element-model.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [elastic anisotropy](/plasticity/elastic-anisotropy.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 232, 233, 234
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 61
[^R0063]: Another perspective on elastic and plastic anisotropy of textured metals (2021), p. 2, 6
[^R0064]: Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation (2013), p. 1
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 7, 10
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 33, 48, 92, 197
[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 2, 18
[^R0111]: Deformation Microstructure and Recovery (2020), p. 33
[^R0122]: Through-Thickness Stresses in Automotive Sheet Metal after Plane Strain Channel Draw (2014), p. 4
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 37, 42, 61, 62
[^R0275]: Strain path dependence of flow curves (1991), p. 5
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 3, 8
[^R0356]: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy (2022), p. 5, 7, 8
[^R0375]: Deformation Twinning and High Strain Rate Deformation of HCP Metals - Paper Reviews (), p. 8, 14, 20
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 188, 193
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 92, 105, 110, 111
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 5, 15
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 15, 16, 20, 22
