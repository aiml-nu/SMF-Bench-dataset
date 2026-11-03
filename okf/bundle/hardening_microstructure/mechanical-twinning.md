---
type: Phenomenon
title: mechanical twinning
description: Mechanical twinning is a deformation mode in which a small crystal volume shears into a mirror-image orientation across twin planes, requiring dislocation activity and common in hcp and bcc metals.
tags:
- twinning
- deformation
- hcp
- texture
- work hardening
- magnesium
sources:
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
- id: R0375
  resource: /references/R0375.md
  title: Deformation Twinning and High Strain Rate Deformation of HCP Metals - Paper Reviews
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Mechanical twinning is a deformation mode in which a small volume of the crystal lattice is reoriented by shear into a mirror-image orientation, separated from the untwinned lattice by twin planes. It requires dislocation activity and, unlike diffusional phase transformations, proceeds at ambient temperature without diffusion. It is most common in hcp and bcc metals.

# Key facts

### Mechanism and strain
- Twinning causes a sudden reorientation of a small volume of lattice, unlike slip, which is gradual [^R0131]
- Permanent deformation occurs by shear on twin planes at ambient temperature without diffusion, giving much larger shear strain than displacive transformations [^R0373]
- Twinning requires dislocation activity, unlike phase transformations, which are separate modes of deformation [^R0375]

### Conditions of activation
- In BCC and HCP metals twinning is most common at high strain rates and low temperatures, because these raise the flow stress to the level needed for twin formation [^R0375]
- Twinning usually occurs before macro-yielding and in many cases is inhibited by significant plastic deformation [^R0375]
- FCC metals have lower strain-rate sensitivity and higher work hardening ability, so twinning in them occurs only after significant plastic deformation [^R0375]
- In hcp metals twinning can be activated by tension or compression of the c-axis, depending on whether it elongates or shortens the c-axis [^R0131]
- At room temperature tensile twinning is by far the most observed twinning mechanism in magnesium [^R0131]
- The most common twinning mode in magnesium is {10-12} extension twinning, which accommodates extension along the c-axis [^R0416]

### Effect on hardening and ductility
- Mechanical twinning subdivides grains, increasing barriers to slip and thereby increasing the work hardening rate [^R0375]
- Twinning shear contributes directly to plastic deformation and decreases the work hardening rate [^R0375]
- Twinning and strain-induced martensite both inhibit dislocation movement, which raises strain hardening [^R0373]
- Good ductility and high strain hardening rate of nano-grained or ultrafine-grained austenitic structures are attributed to mechanical twinning [^R0373]
- Grain refinement by reversion annealing shifts deformation from strain-induced martensite (coarse grains) to twinning (nano/ultrafine grains), with many stacking faults acting as precursors to twinning [^R0373]

### Texture effects in magnesium
- {10-12}<10-11> extension twinning rotates the basal planes by 86.3 degrees, aligning c-axes with the compression direction [^R0416]
- This reorientation limits ductility of magnesium extrusions under compression along the extrusion direction [^R0416]
- Extension twinning cannot be used for rolling with a basal texture [^R0416]
- In magnesium, extension twinning strongly changes texture under compression along the extrusion direction [^R0416]

# Equations
No equations were given in the source notes.

# Practical guidance
- For magnesium extrusions loaded in compression along the extrusion direction, the 86.3 degree basal reorientation by extension twinning limits ductility [^R0416]
- Extension twinning cannot be used for rolling with a basal texture [^R0416]

# Related concepts

- [slip system](/plasticity/slip-system.md)
- [hcp metal deformation](/plasticity/hcp-metal-deformation.md)
- [magnesium](/plasticity/magnesium.md)
- [grain refinement](/hardening_microstructure/grain-refinement.md)
- [stacking fault energy](/hardening_microstructure/stacking-fault-energy.md)
- [strain induced martensite transformation](/hardening_microstructure/strain-induced-martensite-transformation.md)
- [strain hardening rate](/hardening_microstructure/strain-hardening-rate.md)
- [twinning-induced plasticity](/hardening_microstructure/twinning-induced-plasticity.md)
- [twinning stress](/hardening_microstructure/twinning-stress.md)
- [slip](/hardening_microstructure/slip.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)

[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 16, 18
[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 31, 150
[^R0375]: Deformation Twinning and High Strain Rate Deformation of HCP Metals - Paper Reviews (), p. 2, 3, 9
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 3
