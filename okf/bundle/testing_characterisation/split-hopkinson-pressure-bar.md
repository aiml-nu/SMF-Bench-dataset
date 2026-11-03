---
type: Test Method
title: split hopkinson pressure bar
description: Split Hopkinson pressure bar is a stress-wave apparatus (Kolsky bar) for dynamic compression tests at strain rates up to about 10,000 per second, with miniature variants reaching about 10^5 per second.
tags:
- hopkinson bar
- kolsky bar
- high strain rate
- dynamic testing
- stress wave
- compression test
aliases:
- split Hopkinson pressure bar
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0134
  resource: /references/R0134.md
  title: 'Book review: Plane-Strain Slip-Line Fields for Metal-Deformation Processes (Johnson, Sowerby, Venter)'
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The split Hopkinson pressure bar, also called the Kolsky apparatus, is a wave-propagation test device for compression tests at very high strain rates. It uses stress waves in elastic bars to deduce specimen stress and strain rate. It is used for material testing at strain rates up to about 10,000 per second [^R0134].

# Key facts

### Range and apparatus
- High-rate material testing up to strain rates of about 10,000 per second is reviewed, with the split Hopkinson pressure bar treated at length [^R0134].
- Miniature Hopkinson bars have been developed for nanocrystalline and amorphous materials, reaching about 10^5 per second [^R0374].
- A bar diameter of 20 mm was used for compression at 3000 to 5000 1/s, and an 8 mm bar was used to reach 18000 1/s on 2 mm high specimens [^R0055].

### Data interpretation
- At high rates, interpreting experiments requires inelastic wave analysis with assumed constitutive properties [^R0134].
- This interpretation can lead to an iterative property determination that may not have a unique solution [^R0134].

# Equations
- Specimen stress from the transmitted wave: $\sigma = E_{bar}\frac{A_0}{A}\varepsilon_T$, where $E_{bar}$ is the bar Young's modulus, $A_0$ the initial specimen area, $A$ the current specimen area, and $\varepsilon_T$ the transmitted strain [^R0374].
- Specimen strain rate from the reflected wave: $\dot{\varepsilon} = -\frac{2c_0}{L}\varepsilon_R$, where $c_0$ is the elastic wave speed, $L$ the specimen length, and $\varepsilon_R$ the reflected strain [^R0374].

# Practical guidance
- Bar diameter was chosen to suit the rate: a 20 mm bar for 3000 to 5000 1/s, and an 8 mm bar with 2 mm high specimens to reach 18000 1/s [^R0055].

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [upsetting test](/testing_characterisation/upsetting-test.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [taylor solid cylinder impact test](/testing_characterisation/taylor-solid-cylinder-impact-test.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 130
[^R0134]: Book review: Plane-Strain Slip-Line Fields for Metal-Deformation Processes (Johnson, Sowerby, Venter) (1982), p. 1
[^R0374]: High strain rate properties of metals and alloys (2008), p. 4, 5
