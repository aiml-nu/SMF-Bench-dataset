---
type: Model
title: yield surface
description: The boundary in stress space that separates elastic states from plastically deforming states, whose size, shape, centre and orientation depend on the material, yield definition and loading history.
tags:
- yield surface
- plasticity
- stress space
- hardening
- anisotropy
- yield criterion
sources:
- id: R0016
  resource: /references/R0016.md
  title: Microstructural-informed plasticity with reinforcement learning guided data exploration
- id: R0032
  resource: /references/R0032.md
  title: Yield criteria for anisotropic elasto-plastic metals
- id: R0037
  resource: /references/R0037.md
  title: Yield Surface (Metal Plasticity - Lesson 2)
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0063
  resource: /references/R0063.md
  title: Another perspective on elastic and plastic anisotropy of textured metals
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
- id: R0097
  resource: /references/R0097.md
  title: A plasticity model with yield surface distortion for non proportional loading
- id: R0098
  resource: /references/R0098.md
  title: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation
- id: R0099
  resource: /references/R0099.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description)
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
- id: R0105
  resource: /references/R0105.md
  title: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor
- id: R0107
  resource: /references/R0107.md
  title: Modeling anisotropic yield surface evolution
- id: R0108
  resource: /references/R0108.md
  title: 'On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework'
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
- id: R0126
  resource: /references/R0126.md
  title: A plane stress anisotropic plastic flow theory for orthotropic sheet metals
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
- id: R0281
  resource: /references/R0281.md
  title: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
- id: R0294
  resource: /references/R0294.md
  title: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading
- id: R0297
  resource: /references/R0297.md
  title: Nonlinear Strain Paths (A/SP 061, Project LM064)
- id: R0299
  resource: /references/R0299.md
  title: Deep learning predicts path-dependent plasticity
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The yield surface is the boundary in stress (or strain) space separating elastic states from plastic states. In one dimension the threshold is a single yield point, while in three dimensions it becomes a surface; stress states can lie on or inside it but not outside. Its size, shape and position depend on the yield criterion, the offset definition, and the loading history.[^R0037][^R0037][^R0104][^R0100]

# Key facts

### Definition and role
- The yield surface defines the limit beyond which a material undergoes irreversible (plastic) deformation.[^R0100]
- Inside the yield surface the material behaves elastically; f<0 indicates elastic behaviour, f=0 indicates elastoplastic behaviour, and f>0 is physically impossible.[^R0100][^R0100][^R0100]
- Stress states inside the yield surface are elastic; the surface is written as a yield function minus a limiting value equal to zero.[^R0131]
- Materials capable of plastic deformation have an elastic range bounded by the yield surface, a closed domain in stress or strain space.[^R0104]
- Yield surfaces are drawn in principal stress coordinates, with the hydrostatic axis at equal principal stresses; the deviatoric plane is perpendicular to it.[^R0038]
- A yield surface is a surface in 3D principal stress space that circumscribes an elastic state of stress.[^R0077]
- Metals are practically insensitive to hydrostatic pressure, so yield criteria are expressed in stress invariants.[^R0131]
- Yield and failure functions are written in terms of stress invariants I1, J2, J3 and the Lode angle.[^R0077]

### Shape and convexity
- The yield surface of actual materials is mainly smooth, though it may develop pointed pyramidal or conical vertices; sharp corners are seldom seen experimentally, while high curvature at the loading point is often observed.[^R0104][^R0104]
- Experiments suggest yield surfaces of metals are convex in Cauchy stress space when elastic response inside the surface is linear and unaffected by plastic flow.[^R0104]
- For convex yield surfaces the plastic strain rate is directed along the outward normal; non-convex yield surfaces violate the maximum-dissipation assumption of classical plasticity.[^R0032]
- At a corner of the yield surface the plastic strain-rate must lie in the cone of normals at that point.[^R0051]
- Yield surfaces of hcp single crystals become sharply non-convex at transitions between twinning and prismatic slip dominance, e.g. at rho equal to 135 and 315 degrees.[^R0131][^R0131]
- Polycrystal yield surfaces built from the continuum slip model are polyhedra with corners where several slip systems are simultaneously critical.[^R0281]
- The Cazacu-Barlat yield locus in plane stress becomes triangular with rounded corners when tension-compression asymmetry is present, rather than elliptic.[^R0043]
- Non-textured Mg polycrystal yield surfaces are close to elliptic von Mises shape at small and large strains, but show asymmetry at intermediate strains.[^R0131][^R0131]
- Materials show a wide range of yield surface shapes; position, dimensions and shape are affected by the probing technique, loading paths and yield definition.[^R0100]

### Initial yield surface and anisotropy
- The yield surface of a virgin polycrystalline metal is isotropic and becomes anisotropic after plastic deformation.[^R0107]
- The initial yield surface of an as-received metal can be well represented by the isotropic Huber-Mises criterion with virtually no shift from the origin.[^R0100]
- The Huber-von Mises-Hencky isotropic yield surface has an axis ratio of 1.73; an axis ratio of a measured ellipse considerably below 1.73 indicates initial anisotropy.[^R0100]
- As-received CP-Ti showed initial anisotropy with an axis ratio of 1.24 (0.01% offset) versus 1.73 for an isotropic von Mises surface, mainly a distinct shear strength difference.[^R0100]
- Wrought SS316L initial yield stress at 0.005% offset was 280 MPa in tension and -301 MPa in compression, showing tension-compression asymmetry; LPBF XY specimens reached 372 MPa in tension.[^R0100]
- The strength differential SDY = 2(sigma_t - sigma_c)/(sigma_t + sigma_c) quantifies tension-compression asymmetry of the yield stress.[^R0063]
- Anisotropic yield surfaces describe direction-dependent yielding of sheet metal and can be calibrated from microstructure simulations.[^R0100]
- Hill's yield criterion for anisotropic sheets is used for anisotropic materials and planar anisotropy.[^R0456]

### Pre-deformation and evolution
- Pre-deformation substantially changes the size, shape and position of the subsequent yield surface, with effects depending on loading path and material type.[^R0100]
- Subsequent yield surfaces after pre-deformation may translate, distort, expand or shrink relative to the initial surface, depending on the pre-strain path.[^R0100][^R0100][^R0100][^R0100]
- Even a small plastic pre-strain of 5% under monotonic preloading at room temperature significantly distorts the yield surface; the axis ratio decreases and stabilises with further pre-strain up to about 15%.[^R0100]
- Monotonic pre-straining translates the yield surface centre in the direction of preloading, indicating directional anisotropy develops.[^R0100]
- Pre-straining by tension creep at elevated temperature changes the yield surface less than room-temperature pre-straining for the same strain, because high temperature alters microstructural evolution and hardening.[^R0100]
- Pre-deformation of CP-Cu by 1% monotonic tension translates the yield surface in the pre-strain direction, with the tensile yield point increasing by about 35 MPa (24%) relative to the initial yield point.[^R0100]
- Combined tension and cyclic torsion pre-deformation of CP-Cu at ±0.2% torsional strain amplitude reduces the shear yield direction by about 32-38 MPa while axial yield stress stays comparable to the initial surface.[^R0100]
- Pre-deformation by combined tension and cyclic torsion can enlarge the tensile yield and reduce compressive and shear yield, while the yield surface shrinks in the opposite direction to pre-deformation.[^R0100][^R0100]
- For CP-Ti, subsequent yield surfaces after tension with cyclic torsion decrease in size compared with monotonic tensile pre-deformation, and their dimensions depend on the preloading direction.[^R0100]
- For aluminum-stabilized steel prestretched in X-direction, the yield loci enlarge and distort with increasing prestrain, becoming oblate opposite to the prestrain vector, with the major axis rotating toward the direction perpendicular to the x-stress axis.[^R0456][^R0456]
- For aluminum, increasing thickness reduction by prestrain decreases anisotropy and changes the yield locus shape from hexagonal to elliptical, with the major axis perpendicular to the prestrain vector.[^R0456]
- Yield surfaces of prestrained anisotropic materials cannot in general be approximated by surfaces of revolution about the prestrain vector.[^R0456]
- Yield surfaces of aluminium alloy Al6061-T6511 show higher curvature in the loading direction than in the reverse direction after finite tensile deformation.[^R0108]
- Isotropic hardening expands the yield surface uniformly without translation, while kinematic hardening translates it without expansion; kinematic hardening can capture the Bauschinger effect.[^R0131][^R0105]
- For a hardening material the flow stress increases monotonically with effective plastic strain, so the yield surface expands during plastic deformation.[^R0104][^R0037]
- Hardening in the GYS model is distortional and not self-similar, because the hardening coefficients evolve and the yield surface can deform as well as expand.[^R0043]
- The size of the yield surface is governed by isotropic hardening and the scalar effect of kinematic hardening under monotonic loading.[^R0277]
- Equivalent plastic strain and plastic work are not sufficient scalar measures of the state of plasticity for hcp materials because isostrain and isowork contours differ.[^R0131][^R0131]
- Machine-learned yield functions can be trained so that their zero level set represents the yield surface, and their level sets can be predicted for a given internal variable such as accumulated plastic strain.[^R0016][^R0016][^R0016]
- Yield surface evolution can be described in a data-driven way for isotropic, kinematic, rotational and frictional hardening, including size, shape, translation and rotation changes.[^R0016]

### Experimental determination and definition dependence
- The yield surface of a material can be identified experimentally by probing yield points in several stress or strain directions and fitting a curve through them.[^R0100][^R0100]
- Yield points were obtained from sequential probes along 17 strain paths in the axial-shear plane, using stress-controlled unloading after strain-controlled loading to limited plastic strain.[^R0100]
- Yield surface shape and size depend on the yield offset definition used, so the chosen offset strain must be reported when comparing surfaces.[^R0100][^R0100]
- Early-yield surfaces (small offset strains) reflect deformation history strongly, while large offset strain definitions (e.g. 0.2%) give nearly isotropic surfaces that erase prior influence.[^R0100]
- Yield surfaces of as-received CP-Cu show clear dependence on the chosen offset strain (0.01% versus 0.005%).[^R0100][^R0100]
- Yield surfaces of Ti-Cu bimetal were fitted with an ellipse using the Szczepinski anisotropic yield equation and least squares, with yield points defined at 0.01% and 0.005% plastic offset strain.[^R0100]
- Experimental yield surfaces of CP-Ti were built from yield points at 0.01% and 0.005% offset plastic strain; the choice of offset changes the fitted ellipse.[^R0100]
- Yield points were defined at a 0.01% offset strain for CP-Cu; the 0.005% offset gave a different yield surface size.[^R0098]
- In the thesis, yield surfaces were built from yield points at 16 loading directions and fitted with an ellipse-like anisotropic yield condition by least squares.[^R0100]
- Determining selected cross-sections of the yield surface is possible with thin-walled tubular and cruciform specimens under complex stress states.[^R0099]
- Yield surfaces cannot be predicted from uniaxial tests alone because each material responds differently to complex stress states.[^R0100]
- Tracing the yield surface through a sharp strain path change is feasible only if accumulated plastic strain and hardening during the change are small.[^R0302][^R0302]
- If initial yield stresses are measured reliably, the smoothness condition on the flow surface may be relaxed to describe directional flow stresses at small strains below 1%.[^R0126]
- Yield points are determined by integrating the model until an accumulated equivalent plastic strain of 5 microstrain is reached.[^R0105]
- Plastic deformation is defined to start when the plastic energy of the RVE increases by a threshold of 1 mJ; yield surfaces are reconstructed by loading along 40 paths.[^R0299]

### Specific materials and reported values
- The yield surface was identified for FCC (CP-Cu, SS316L), HCP (CP-Ti) and HCP-FCC bimetallic (Ti-Cu) materials, with small discrepancies between experimental and fitted surfaces.[^R0100]
- For 2024-T4 aluminium the identified initial yield stress is 156 MPa.[^R0097]
- For the dual phase steel, yield points from the virtual laboratory agreed well with the Barlat89 yield locus fitted to experimental data.[^R0094]
- The von Mises yield surface is adopted with fixed shape while size and centre may evolve, since DP600 is nearly isotropic.[^R0294]
- For deep draw quality steel tubes, the Yld-2000-2d model with exponent M=6 was verified for linear strain paths.[^R0297]
- Yield surfaces for shear yielding (negative volumetric stress) and crazing (positive volumetric stress) differ.[^R0113]
- The phase field model predicts no yielding when the volumetric stress is below about 10 MPa under biaxial plane strain loading of PMMA.[^R0113][^R0113]
- The von Mises criterion predicts a shear to plane strain tension stress ratio of 0.50, whereas measured ratios for the tested steels and aluminium were 0.53 to 0.60.[^R0302][^R0302]
- The yield surface of a virgin polycrystalline metal is isotropic and becomes anisotropic after plastic deformation.[^R0107]
- Yield surface identification was applied to FCC, HCP and bimetallic materials, and the method was found robust.[^R0100]

# Equations
- Yield surface in stress space: $f(T,H)=0$, where $T$ is the stress tensor and $H$ the internal variables describing plastic history.[^R0104]
- Yield surface in strain space: $g(E,H)=0$, where $E$ is the strain tensor and $H$ the internal variables.[^R0104]
- Huber-Mises yield stress for an isotropic material: $\sigma_Y = \sqrt{3J_2}$, where $J_2$ is the second invariant of the stress deviator.[^R0063]
- Textured yield criterion: $\sigma_Y = \frac{\alpha}{2}[(\sigma_1-\sigma_3)+\mu_\phi(p-\sigma_2)]$, where $\alpha$ scales the maximum shear (between 3/2 and $\sqrt{3}$), $\mu_\phi$ is the friction-like non-glide coefficient and $p$ is the mean stress.[^R0063]
- Von Mises yield function: $f=\sqrt{\tfrac{3}{2}}\lVert \mathbf{s}-\boldsymbol{\alpha}\rVert-R$, where $\mathbf{s}$ is the deviatoric stress, $\boldsymbol{\alpha}$ the backstress and $R$ the yield surface size.[^R0294]
- Hill-type yield function: $\phi = \sqrt{(\mathrm{dev}\Sigma - Q_{kin}) : H : (\mathrm{dev}\Sigma - Q_{kin})} - Q_{iso} - Q_0$, where $\Sigma$ is the Mandel stress, $Q_{kin}$ the back stress, $H$ the fourth-order Hill tensor, $Q_{iso}$ the isotropic hardening variable and $Q_0$ the initial yield stress.[^R0108]
- Subsequent yield magnitude after prestrain: $\sigma_\omega = A + B\cos\omega + C\cos 2\omega$, where $\omega$ is the angle to the prestrain stress vector and $A$, $B$, $C$ depend on the subsequent strain.[^R0456]
- Initial yield stress as average norm: $\bar{y}=\langle\|S_i^O\|\rangle$, the average norm of measured yield stresses $S_i^O$ on virgin material.[^R0097]
- Stress ratio defining loading path direction in the principal plane: $\alpha = \lambda_3/\lambda_1$.[^R0038]

# Practical guidance
- Report the offset strain definition (e.g. 0.01% or 0.005%) whenever yield surfaces are compared, since shape and size depend on it.[^R0100][^R0098]
- Use accurate yield surface models in finite element simulations of components under multiaxial operational loads, because uniaxial data alone are insufficient.[^R0100][^R0104]
- Use uniaxial tests to determine the constants A, B, C of the prestrain-dependent yield magnitude relation.[^R0456]
- Evaluate the normality rule and non-proportional loading response using the yield surface normal, since its shape governs the flow direction.[^R0097][^R0297]

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [anisotropy](/plasticity/anisotropy.md)
- [associated flow rule](/plasticity/associated-flow-rule.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [pre-deformation](/hardening_microstructure/pre-deformation.md)
- [offset yield strength](/testing_characterisation/offset-yield-strength.md)
- [yield point](/plasticity/yield-point.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)

[^R0016]: Microstructural-informed plasticity with reinforcement learning guided data exploration (2021), p. 7, 8, 9, 11
[^R0032]: Yield criteria for anisotropic elasto-plastic metals (1995), p. 4
[^R0037]: Yield Surface (Metal Plasticity - Lesson 2) (2019), p. 3, 4, 6
[^R0038]: Slides on Yield Criteria (2018), p. 15, 16
[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 33, 44, 45
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 31, 41
[^R0063]: Another perspective on elastic and plastic anisotropy of textured metals (2021), p. 5
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 226
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 3, 11
[^R0097]: A plasticity model with yield surface distortion for non proportional loading (2001), p. 1, 11, 13
[^R0098]: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation (2025), p. 4, 7
[^R0099]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description) (2020), p. 1
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 11, 17, 21, 37, 40, 43, 48, 50, 52, 53, 55, 83, 86, 92, 93, 94, 117, 118, 122, 123, 136, 137, 138, 143, 157, 158, 175, 185, 195, 197
[^R0104]: Mechanics of Materials: Plasticity (2016), p. 2, 3, 12, 22
[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 2, 14
[^R0107]: Modeling anisotropic yield surface evolution (2021), p. 1
[^R0108]: On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework (2014), p. 6, 8, 19
[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 94, 95, 102
[^R0126]: A plane stress anisotropic plastic flow theory for orthotropic sheet metals (2006), p. 25, 35
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 27, 28, 30, 50, 51, 54, 55, 59
[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 4
[^R0281]: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals (1970), p. 7, 9
[^R0294]: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading (2021), p. 3, 4
[^R0297]: Nonlinear Strain Paths (A/SP 061, Project LM064) (2012), p. 5, 10
[^R0299]: Deep learning predicts path-dependent plasticity (2019), p. 4
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 71, 78, 79
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 108, 109, 112, 411
