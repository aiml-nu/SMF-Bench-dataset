---
type: Equipment
title: cruciform specimen
description: A cross-shaped specimen loaded in two directions on a biaxial machine to produce plane-stress strain states in its central gauge area.
tags:
- biaxial testing
- cruciform specimen
- plane stress
- forming limits
- test specimen
- sheet metal
sources:
- id: R0045
  resource: /references/R0045.md
  title: Study of Anisotropic Behavior in Sheet Metal Forming
- id: R0099
  resource: /references/R0099.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description)
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
- id: R0450
  resource: /references/R0450.md
  title: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A cruciform specimen is a cross-shaped (plate with arms) test specimen used in biaxial tension tests to load a sheet in two directions. Its central gauge area is strained under plane stress to produce various strain states. The specimen is tested on biaxial machines, such as an Instron 8800 [^R0099]. [^R0450]

# Key facts

### Advantages over other tests
- A cruciform biaxial test avoids lubricant systems, which fail at high temperature in Nakajima tests, so fracture initiation at undesirable locations is avoided [^R0450].

### Geometry and failure control
- Slots in the arms control failure location and suppress corner stress concentrations; without slots, stress concentrates in the corner regions so failure would occur outside the centre test region [^R0296].
- The specimen has a reduced-thickness centre test area [^R0296].
- Only one quarter of the cruciform is modelled in finite element analysis, using symmetry [^R0296].
- The gauge area is small [^R0450].

### Hot-test modification
- For hot tests the design was modified by removing vertical arm slits, reducing the opposite slit distance from 20 to 17.5 mm, increasing adjacent notch distance from 20 to 26 mm, and increasing slits per horizontal arm from 2 to 4, so the centre heats to a higher temperature than the arm notches [^R0450].
- The modification was necessary because the original design gave a maximum temperature in the vertical arm notches about 33 °C above the centre, which would cause premature fracture outside the gauge area [^R0450].

### Loading and specimen examples
- Peak force in plane-strain tension reached about 27.5 kN, close to the rig loading capacity [^R0450].
- For 5754O, cruciform specimens of 1 mm thickness were made by laser cutting [^R0045].
- Cruciform specimens are tested on an Instron 8800 biaxial testing machine, described as the first such machine in Poland [^R0099].

# Practical guidance
- Include slots in the arms to move failure into the centre test region and suppress corner stress concentrations [^R0296].
- For hot testing, arrange slits so the centre heats above the arm notches, avoiding premature fracture outside the gauge area [^R0450][^R0450].

# Related concepts

- [biaxial tension test](/testing_characterisation/biaxial-tension-test.md)
- [biaxial tensile test](/testing_characterisation/biaxial-tensile-test.md)
- [yield surface](/plasticity/yield-surface.md)
- [biaxial testing](/testing_characterisation/biaxial-testing.md)
- [direct resistance heating](/rate_temperature/direct-resistance-heating.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)

[^R0045]: Study of Anisotropic Behavior in Sheet Metal Forming (2024), p. 6
[^R0099]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description) (2020), p. 1
[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 43, 44, 45
[^R0450]: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions (2022), p. 4, 7, 8, 20, 24, 32
