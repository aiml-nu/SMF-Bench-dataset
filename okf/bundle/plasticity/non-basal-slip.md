---
type: Phenomenon
title: non-basal slip
description: Dislocation slip in hcp magnesium on planes other than the basal plane, mainly prismatic and pyramidal a-type (and c+a-type) slip, which supplies the independent slip systems needed for polycrystal ductility.
tags:
- non-basal slip
- hcp magnesium
- a-type dislocations
- prismatic slip
- pyramidal slip
- AZ31B
sources:
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Non-basal slip is dislocation glide in hcp magnesium on planes other than the basal plane, principally prismatic and pyramidal planes with a/3<11-20> (a-type) Burgers vectors. It supplies the independent slip systems needed for polycrystal ductility and controls the anisotropy and formability of AZ31B. Early studies regarded it as active mainly at high temperature, whereas later evidence indicates substantial activity at room temperature.

# Key facts

### Evidence at room temperature
- Non-basal a-type dislocations were observed extensively by TEM in AZ31B polycrystals at room temperature, showing non-basal slip is an important deformation mechanism [^R0409]
- Straight dislocations with line direction a/3<11-20> are most likely screw dislocations pseudo-locked at basal/prismatic or basal/pyramidal intersections, suggesting non-basal slip [^R0409]
- At least 50% of a-type dislocations in one grain were curved or looped, indicating glide on non-basal planes at room temperature [^R0409]
- Extensive non-basal cross-slip of a-type dislocations provides at least four independent slip systems in magnesium polycrystals [^R0409]

### Role in ductility
- Early single crystal studies found only two easy basal slip systems in magnesium, which fails the Taylor criterion of five independent slip systems for generalized ductility [^R0409]
- Non-basal a-type slip was historically seen only at high temperatures (above about 180 C), which was used to explain magnesium's elevated temperature ductility [^R0409]

### Simulation estimates
- Polycrystal simulations required a prismatic to basal CRSS ratio of about 2.5 to fit room temperature r-values, implying substantial non-basal a-type slip at room temperature [^R0409]
- According to simulations, the relative activity of non-basal dislocations may approach 80% of strain accommodation during transverse direction tension at room temperature [^R0409]

# Equations
- $\frac{\tau_{\text{prismatic}}}{\tau_{\text{basal}}} \approx 2.5$, where $\tau_{\text{prismatic}}$ is the prismatic critical resolved shear stress and $\tau_{\text{basal}}$ is the basal critical resolved shear stress, fitted to room temperature r-values [^R0409]

# Practical guidance
- Non-basal slip should be included in polycrystal models of AZ31B at room temperature, since basal slip alone cannot satisfy the Taylor criterion and the simulated non-basal contribution is large [^R0409]

# Related concepts

- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [taylor criterion](/plasticity/taylor-criterion.md)
- [schmid factor](/plasticity/schmid-factor.md)
- [basal slip](/plasticity/basal-slip.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [normal anisotropy](/plasticity/normal-anisotropy.md)
- [texture](/hardening_microstructure/texture.md)

[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 2, 3, 17, 21, 24, 25, 26, 27
