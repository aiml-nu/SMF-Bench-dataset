---
type: Phenomenon
title: shear band
description: A narrow band of intense localized plastic shear strain that forms after material instability and can lead to rupture or slant fracture.
tags:
- shear band
- plastic localisation
- instability
- fracture
- surface roughening
- wiredrawing
sources:
- id: R0006
  resource: /references/R0006.md
  title: Microstructure Clones
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0517
  resource: /references/R0517.md
  title: A review on plastic deformation induced surface/interface roughening of sheet metallic materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A shear band is a narrow zone of intensely concentrated plastic shear strain that forms after mechanical instability (bifurcation) along planes of maximum shear stress. It can precede final fracture, and in some cases is itself the onset of failure. Shear bands also appear at die entrances and exits during wiredrawing, where they define the deformation cross.[^R0050][^R0055][^R0317]

# Key facts

### Formation and instability
- Failure by mechanical instability usually involves one or more shear bands; material separation across them proceeds by void nucleation to coalescence at smaller length scales.[^R0050]
- Shear bands may form from thermal softening alone, without cavitation damage, and a yield surface vertex combined with thermal softening increases shear band propensity.[^R0050]
- At higher shear strain rates (above about 50/s) a maximum in shear stress is observed, most likely due to thermal softening.[^R0050]
- Rice's localisation criterion gives necessary conditions for loss of ellipticity in rate-independent plasticity.[^R0050]
- Without stabilizing factors, localization in a shear band can occur suddenly after the instability point.[^R0456]

### Role in fracture
- In sheet metal forming, the onset of 3D local bifurcation (shear band mode) can be regarded as the onset of fracture, whereas in bulk forming final fracture is significantly delayed after shear band initiation.[^R0055]
- Within the shear band, the material is selectively weakened by concentrated plastic straining under traction on the band surface, so final fracture may occur by cleavage in the band.[^R0055]
- The cleaving instability limit is significantly higher than the shear band initiation limit in upsetting of a cylinder, so bulk forming can continue beyond shear band onset.[^R0055]
- Shear bands can rupture crack-free specimens and drive slant fracture.[^R0050][^R0055]

### Occurrence in specific processes
- A V-shaped shear band forms above each porthole hole during extrusion welding, and a new one forms when flow turns laterally into the weld chamber.[^R0317]
- Shear bands in cylinder and plane strain compression show alternating regions of high and low strain rate.[^R0317]
- Two high strain-rate zones occur near the wire surface, one at the die entrance and one at the die exit, where material flow direction changes.[^R0317]
- Peak contact pressures in normal wiredrawing occur at the same positions where the internal shear bands start on the wire surface.[^R0317]

### Microstructure and surface effects
- In clone set 5.x the shear band axial strain in grain 1 at 2.8% global strain was 44% lower in clone 5.4 than in clones 5.1 and 5.2 and 31% lower than in clone 5.3.[^R0006]
- The shear band location in three of four 5.x clones was repeatable, suggesting microstructure rather than surface defects controls it.[^R0006]
- The presence of shear bands is considered the main factor generating surface roughening, and roughening is attributed to deformation bands distributed through the sheet thickness.[^R0517]
- Strain-induced grains popping out of the surface are attributed to the anisotropic nature of plastic strain within grains.[^R0517]
- Shear bands are believed to induce surface roughness and grain rotation at free and semi-free surfaces.[^R0517]

# Practical guidance
- Where microstructure controls band location, repeatable band positions can be expected across nominally similar clones.[^R0006]

# Related concepts

- [strain localization](/formability_failure/strain-localization.md)
- [ductile fracture](/formability_failure/ductile-fracture.md)
- [twin](/hardening_microstructure/twin.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [void coalescence](/formability_failure/void-coalescence.md)
- [thermal softening](/rate_temperature/thermal-softening.md)
- [plastic instability](/formability_failure/plastic-instability.md)
- [shear failure](/formability_failure/shear-failure.md)
- [local bifurcation](/formability_failure/local-bifurcation.md)
- [cleaving instability](/formability_failure/cleaving-instability.md)
- [dead zone](/process_design_simulation/dead-zone.md)
- [partial shearing test](/testing_characterisation/partial-shearing-test.md)

[^R0006]: Microstructure Clones (2025), p. 10
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 21, 23, 39, 43
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 39, 43, 44
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 247, 265, 436, 439
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 230
[^R0517]: A review on plastic deformation induced surface/interface roughening of sheet metallic materials (2021), p. 3, 5
