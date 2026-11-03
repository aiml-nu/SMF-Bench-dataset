---
type: Test Method
title: neutron diffraction
description: Neutron diffraction is a non-destructive method that measures lattice strains and residual stresses deep inside engineering materials using highly penetrating thermal neutrons.
tags:
- neutron diffraction
- residual stress
- lattice strain
- penetration depth
- in situ testing
- bulk measurement
sources:
- id: R0137
  resource: /references/R0137.md
  title: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength
- id: R0306
  resource: /references/R0306.md
  title: Introduction to Residual Stress
- id: R0309
  resource: /references/R0309.md
  title: Analysis of residual stresses
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
- id: R0313
  resource: /references/R0313.md
  title: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection
- id: R0314
  resource: /references/R0314.md
  title: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Neutron diffraction measures strain from changes in lattice spacing using neutrons, which penetrate engineering materials to depths of many centimetres. It is a non-destructive method for residual stress and elastic lattice strain measurement in the interior of components, and it can also be used in situ during loading. The technique requires a thermal neutron source, such as a nuclear reactor, and specialist facilities.

# Key facts

### Penetration and measurement range
- Neutrons penetrate far deeper than X-rays, allowing measurement from near-surface depths of about 0.2 mm down to bulk measurements up to about 100 mm in aluminium or 25 mm in steel [^R0313]
- For wavelengths comparable to atomic spacing, neutrons penetrate engineering materials typically many centimetres, far deeper than X-rays [^R0309]
- Thermal neutrons are highly penetrating because they carry no charge, so samples can be studied in situ under hydrostatic pressure, elevated temperature or loading [^R0311]
- Neutron diffraction measures first and second kind residual stresses non-destructively in the interior of parts because the measured volume is large and second kind stresses largely average out [^R0306]

### Capabilities
- Offers excellent penetration and resolution and can produce 3D maps of macro and micro residual stresses [^R0313]
- Particularly useful for validating theoretical and numerical residual stress models because it collects large data sets over the surface and depth [^R0313]
- Used mainly for model validation in some sources; bulk residual stress by full-pattern Rietveld refinement gives volume-averaged stress and serves as independent validation for thick parts [^R0313][^R0314]
- Continuous sources suit single-peak macrostress measurements, while time-of-flight instruments suit multi-peak or full-profile analysis such as multiphase materials or large intergranular strains [^R0309]
- In a round robin, a shrink-fit ring and plug assembly gave strain accuracy of 1e-4, corresponding to a stress resolution of about 7 MPa and a positional tolerance of 0.1 mm [^R0313]

### In situ studies
- In situ diffraction measured phase fractions and elastic lattice strains during tensile loading, partitioning stress between phases [^R0137]
- Loading was applied incrementally, holding each step for about 1800 s to record diffraction patterns [^R0137]
- Stress relaxation during each hold was between 20 and 60 MPa after macroscopic yielding [^R0137]
- Phase fractions were obtained by Rietveld refinement; martensite fraction in the starting condition was estimated from dilatometry because BCT and BCC peaks could not be separated [^R0137]

### Limitations
- Limited to simple shapes, and available only at specialist laboratories [^R0313]
- Cannot be used on very thick components, and is problematic in welds because of lattice constant variations from chemistry changes or microstresses [^R0314]
- Much more expensive and less available than X-ray diffraction, carried out at central facilities; beam time must be booked months in advance in Europe [^R0313]
- Beam time on neutron and synchrotron instruments often must be booked several months in advance [^R0313]
- Neutron fluxes are orders of magnitude lower than synchrotron X-ray fluxes [^R0311]
- Requires a thermal neutron source, so is only possible where nuclear reactors are available, and is very costly [^R0306]
- Sources disagree on destructiveness: one table classifies the method as destructive, while the other notes describe it as non-destructive [^R0313][^R0306]

### Data quality
- Lattice parameter error from Rietveld refinement was about 75 to 150 microstrain; the stress-free reference was measured on small cubes cut from the same plate [^R0314]
- Because the gauge volume was small and aluminium scatters weakly, only full-pattern Rietveld analysis gave usable diffraction patterns [^R0314]

# Equations
- Neutron wavelength from time of flight: $\lambda = h t / (m_n L_n)$, where $t$ is time of flight, $L_n$ is the moderator-to-detector path, $m_n$ is neutron mass and $h$ is Planck's constant [^R0311]
- Lattice strain in direction $i$: $\varepsilon_i=\frac{a_i}{a_{i0}}-1$, where $a_i$ is the measured average lattice parameter and $a_{i0}$ is the stress-free reference lattice parameter [^R0314]

# Practical guidance
- Book beam time several months in advance, since access at central facilities is limited [^R0313]
- Measure a stress-free reference lattice parameter on small cubes cut from the same material when computing lattice strain [^R0314]
- Use full-pattern Rietveld analysis when the gauge volume is small or the material scatters weakly [^R0314]

# Related concepts

- [x-ray diffraction](/testing_characterisation/x-ray-diffraction.md)
- [x-ray diffraction residual stress measurement](/testing_characterisation/x-ray-diffraction-residual-stress-measurement.md)
- [synchrotron diffraction](/testing_characterisation/synchrotron-diffraction.md)
- [residual stress](/springback_residual/residual-stress.md)
- [elastic lattice strain](/testing_characterisation/elastic-lattice-strain.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [residual stress of the first kind](/springback_residual/residual-stress-of-the-first-kind.md)
- [micro residual stress](/springback_residual/micro-residual-stress.md)
- [measurement uncertainty](/testing_characterisation/measurement-uncertainty.md)
- [deep hole method](/testing_characterisation/deep-hole-method.md)

[^R0137]: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength (2019), p. 4
[^R0306]: Introduction to Residual Stress (1987), p. 7, 8, 9
[^R0309]: Analysis of residual stresses (2012), p. 5
[^R0311]: Residual stress and its role in failure (2007), p. 15, 16
[^R0313]: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection (2001), p. 15, 22, 24, 32, 33
[^R0314]: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition (2011), p. 1, 6
