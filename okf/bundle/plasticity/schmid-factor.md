---
type: Property
title: schmid factor
description: The Schmid factor is a geometric orientation factor that converts applied uniaxial stress into resolved shear stress on a slip or twin system.
tags:
- schmid factor
- slip
- crystal orientation
- resolved shear stress
- texture
- plasticity
aliases:
- Schmid factor
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0006
  resource: /references/R0006.md
  title: Microstructure Clones
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Schmid factor is a geometric factor relating applied uniaxial tensile stress to the resolved shear stress on a slip system. It depends on crystal orientation relative to the loading direction, and it sets how readily a slip or twin system is activated. Values near zero mean the system cannot be activated by that load.[^R0003][^R0409]

# Key facts

### Definition and origin
- The Schmid tensor is formed for each slip system from the unit slip direction and unit slip plane normal, so resolved shear stress depends on crystal orientation relative to the sample axes.[^R0003]
- Crystal orientations for analysed grains are set from the Miller indices of the normal and rolling directions, with the orientation matrix formed from their cross product.[^R0003]

### Effect on flow stress and activation
- Lower Schmid factors give higher flow stress.[^R0003]
- The [1̅11] tensile direction has the lowest maximum Schmid factor among three orientations tested, so its flow stress is the highest at room temperature.[^R0003]
- Larger values favour activation of a slip or twin system.[^R0003]
- For basal slip the Schmid factor is near zero when the stress axis lies in the basal plane, so basal slip cannot accommodate strain in those grains.[^R0409]
- A Schmid factor of zero for basal slip occurs when the loads are oriented 90 degrees to the basal plane.[^R0131]

### Observed values
- The prismatic slip system in a grain near the 3 2 5 1 orientation had a Schmid factor of about 0.46, nearly maximised.[^R0409]
- The prismatic a-slip Schmid factor in one grain reached about 0.433, near its maximum.[^R0409]
- In clone set 1.x, parent and twin grains had maximum Schmid factors of about 0.44, nearly equal, and the three grains had near-equal Schmid factors.[^R0006]
- In clone set 5.x, the maximum Schmid factor varied little across the twin boundary, at about 0.45.[^R0006]

### Use in analysis
- Grains with similar Schmid factors deform similarly.[^R0006]
- Schmid factors were calculated for each grain orientation (within 5 degrees of [001]) to convert measured compressive flow stress to critical resolved shear stress.[^R0011]

# Equations
- $\sigma = \tau_{c}/M$, where $\sigma$ is the applied tensile stress, $\tau_{c}$ is the critical resolved shear stress for the slip system, and $M$ is the Schmid factor.[^R0409]
- $M = \cos\lambda \cos\phi$, where $\lambda$ is the angle between the stress axis and the slip direction, and $\phi$ is the angle between the stress axis and the slip plane normal.[^R0409]

# Practical guidance
- Use the Schmid factor to correct measured flow stress for grain orientation, converting it to critical resolved shear stress.[^R0011]

# Related concepts

- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [texture](/hardening_microstructure/texture.md)
- [resolved shear stress](/plasticity/resolved-shear-stress.md)
- [basal slip](/plasticity/basal-slip.md)
- [slip system](/plasticity/slip-system.md)
- [crystal orientation](/testing_characterisation/crystal-orientation.md)
- [crystal orientation effect on bcc single crystal](/hardening_microstructure/crystal-orientation-effect-on-bcc-single-crystal.md)
- [crystal plasticity finite element model](/process_design_simulation/crystal-plasticity-finite-element-model.md)
- [twin](/hardening_microstructure/twin.md)
- [non-basal slip](/plasticity/non-basal-slip.md)
- [twinning](/hardening_microstructure/twinning.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 76, 206, 207, 210, 211
[^R0006]: Microstructure Clones (2025), p. 4, 8
[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 89
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 50
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 19, 23, 24, 26
