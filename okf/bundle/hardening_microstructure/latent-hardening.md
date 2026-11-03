---
type: Phenomenon
title: latent hardening
description: Latent hardening is the hardening of a slip or twin system caused by dislocation activity on other, non-coplanar or secondary systems, which raises the stress needed to activate additional slip.
tags:
- latent hardening
- crystal plasticity
- slip systems
- texture
- r-value
- strain path change
sources:
- id: R0062
  resource: /references/R0062.md
  title: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet
- id: R0108
  resource: /references/R0108.md
  title: 'On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework'
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0279
  resource: /references/R0279.md
  title: 'The strain path dependence of plastic deformation response of AA5754: Experiment and modeling'
- id: R0282
  resource: /references/R0282.md
  title: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Latent hardening is the hardening of a slip system produced by dislocations moving on other slip planes. Currently inactive dislocations must be crossed by active ones, so more stress is needed to activate additional slip systems. In crystal plasticity models it is represented by interaction or hardening coefficients between systems.[^R0282][^R0108][^R0279]

# Key facts

### Mechanisms and origin
- In FCC metals it arises from Lomer-Cottrell, Hirth, co-planar and co-linear dislocation interactions between primary and secondary slip systems.[^R0279]
- It is the hardening of a slip system by dislocations moving on other slip planes, requiring more stress to activate additional slip systems.[^R0282]
- Additional hardening occurs in directions orthogonal to loading due to inactive dislocations that active dislocations must cross.[^R0108]

### Effect on predictions
- Latent hardening is the largest hardening-related influence on predicted r-value, and changing the hardening assumption (latent, direct, isotropic) had the largest effect of the plasticity parameters on predicted r-value.[^R0062]
- Decreasing the latent hardening coefficient increased the predicted r-value, with a maximum change of 0.03 for AA6016.[^R0062]
- It is important for materials with a pronounced variation of the Lankford coefficient.[^R0108]
- Latent hardening gave better texture predictions than isotropic hardening during strain path transition, particularly in the uniaxial path.[^R0282]
- Latent hardening overpredicted the gamma-fiber volume fraction in the biaxial stage, while both hardening models gave similar texture index values at the end of biaxial deformation.[^R0282]
- Modeling AA5754 without latent hardening, using the same self-hardening values, strongly underestimates flow stress during balanced biaxial loading.[^R0279]
- Including latent hardening allowed a crystal plasticity model to predict the flow stress decrease on changing from equal-biaxial to uniaxial deformation in AA5754.[^R0291]
- In polycrystals several deformation modes are active simultaneously within a material point, so latent hardening strongly affects the macroscopic response.[^R0131]

### Parameter values and conditions
- Latent parameters q of 2 for both {110} and {112} families predicted DX54 texture under strain path change more accurately than isotropic hardening (q = 1).[^R0282]
- Latent hardening parameters must be nonzero for selective activation of deformation modes in the crystal plasticity model.[^R0131]
- After moderate pre-strain with a strain path change, latent hardening can be negligible compared with self-hardening and dislocation-solute interaction; only self-hardening is needed below about 10 % pre-strain.[^R0279]
- A best statistical fit for qlatent in AA5754-O was 0.6, below one. The authors suspect recovery affects this value, since measured latent hardening values are usually greater than one.[^R0291]
- Interaction between active slip systems increases yield surface anisotropy early in deformation, but these transient effects reach steady state at larger plastic strain.[^R0062]

### Modelling implementation
- It is modelled as isotropic in all directions orthogonal to the current loading direction in one framework.[^R0108]
- In VPSC it is modelled via a hardening matrix, represented by a coefficient qlatent applied between non-coplanar slip systems.[^R0131]

# Equations
- Interaction parameters in crystal plasticity: $q_{\alpha\beta}$, the hardening of system $\alpha$ caused by activity on system $\beta$.
- Latent hardening coefficient: $q_{\text{latent}}$, applied between non-coplanar slip systems in VPSC; $q=1$ corresponds to isotropic hardening and $q=2$ was used for {110} and {112} families in DX54.[^R0282][^R0291]

# Practical guidance
- Include latent hardening for strain path changes and for materials with pronounced Lankford coefficient variation, since it strongly affects texture and r-value predictions.[^R0108][^R0282]
- Below about 10 % pre-strain, self-hardening alone may suffice for strain path change predictions.[^R0279]

# Related concepts

- [visco-plastic self-consistent model](/process_design_simulation/visco-plastic-self-consistent-model.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [r-value](/plasticity/r-value.md)
- [slip system strength](/hardening_microstructure/slip-system-strength.md)
- [dynamic hardening](/hardening_microstructure/dynamic-hardening.md)
- [cross hardening](/hardening_microstructure/cross-hardening.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [channel die test](/testing_characterisation/channel-die-test.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [strain path dependence](/plasticity/strain-path-dependence.md)
- [slip system](/plasticity/slip-system.md)

[^R0062]: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet (2020), p. 12, 13, 14, 18
[^R0108]: On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework (2014), p. 2, 3, 13
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 35, 37
[^R0279]: The strain path dependence of plastic deformation response of AA5754: Experiment and modeling (2013), p. 3, 5
[^R0282]: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change (2025), p. 2, 8, 16
[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 1, 8, 10
