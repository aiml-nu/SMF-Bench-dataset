---
type: Phenomenon
title: non-schmid effect
description: Deviation of BCC slip-system resolved shear stress from the Schmid law, caused by non-glide stress components that produce tension-compression and twinning/anti-twinning asymmetry.
tags:
- bcc metals
- schmid law
- tension-compression asymmetry
- non-schmid
- crystal plasticity
- slip
aliases:
- non-Schmid effect
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The non-Schmid effect is the deviation of slip in BCC metals from the Schmid law, in which slip activation depends on stress components beyond the glide (resolved) shear stress. These non-glide components produce tension-compression asymmetry and orientation dependence, as well as twinning/anti-twinning asymmetry [^R0003]. In crystal plasticity models it is represented by additional non-Schmid tensors weighted by coefficients [^R0003].

# Key facts

### Origin
- Non-Schmid effects arise because the screw dislocation core transforms before slip, and shear stress components on other planes or normal stresses perpendicular to the Burgers vector influence it [^R0003].

### Asymmetry and orientation dependence
- In BCC metals the non-glide stress components cause tension-compression asymmetry and twinning/anti-twinning asymmetry in flow stress [^R0003].
- Non-Schmid terms make yield magnitudes differ between crystal orientations; yield was higher for the cube [001] tensile direction than for [1̅11] in the reported calibration [^R0003].
- In the dual-phase model the non-Schmid contribution is larger under compression than under tension, giving higher slip activation stress and more mobile dislocation generation in compression [^R0003].
- Pure non-Schmid stress contribution was about 25% higher under compression than tension in the 10x10 synthetic RVE, correlating with deformation hotspots [^R0003].
- Non-Schmid stress contributions in compression promote retexturing and enhanced dislocation density growth, so compression gave higher deformation levels than tension in the study [^R0003].
- Strain hardening differs between tension, compression and shear, partly due to cubic strength characteristics of ferrite and constraint from adjacent grains [^R0003].

### Model parameters
- Three non-Schmid projection terms for the {110} slip family are used to capture tension-compression asymmetry [^R0003][^R0003].
- The model includes three non-Schmid parameters a1, a2, a3 derived from dislocation-based simulations that considered only the {110} family of planes [^R0003].
- Non-Schmid contributions are added to the resolved shear stress through three tensors weighted by a1, a2, a3 and the same boundary-condition factor as the Schmid term [^R0003].

### Temperature dependence
- Non-Schmid effects are expected to be small at room temperature and diminish as temperature rises; using temperature-independent non-Schmid constants therefore overestimates flow stress at room temperature [^R0003].

# Equations
- Effective shear stress on slip system $\alpha$: $\tau_{eff}^\alpha=\tau^\alpha+\sigma_{ns}^\alpha-\tau_\mu^\alpha$, where $\tau^\alpha$ is the Schmid resolved shear stress, $\sigma_{ns}^\alpha$ is the non-Schmid stress, and $\tau_\mu^\alpha$ is the long-range (athermal) back stress [^R0003].

# Practical guidance
- Temperature-independent non-Schmid constants should not be applied at high temperature without accounting for their diminishing effect, since they overestimate room-temperature flow stress [^R0003].

# Related concepts

- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [slip system](/plasticity/slip-system.md)
- [schmid law](/plasticity/schmid-s-law.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [bcc metal plasticity](/plasticity/bcc-metal-plasticity.md)
- [resolved shear stress](/plasticity/resolved-shear-stress.md)
- [schmid factor](/plasticity/schmid-factor.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 25, 26, 28, 37, 41, 42, 74, 76, 80, 104, 106, 110, 137, 147, 172, 173
