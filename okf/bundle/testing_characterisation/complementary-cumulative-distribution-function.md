---
type: Test Method
title: complementary cumulative distribution function
description: The complementary cumulative distribution function gives the probability that an event size or duration is at least a given value, and is preferred to binned PDFs for power-law analysis of experimental data.
tags:
- statistics
- ccdf
- power law
- event size
- distribution
- exponent
sources:
- id: R0010
  resource: /references/R0010.md
  title: Intermittent microplasticity in the presence of a complex microstructure
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The complementary cumulative distribution function (CCDF) is a statistical representation of event sizes that gives the probability that an event is at least as large as a given size. It is a tool for visualising how event sizes or durations are distributed and for comparing datasets by exponent and largest recorded size. It is preferred over binned PDFs for power-law analysis and for continuous experimental data.[^R0011][^R0010]

# Key facts

### Definition and advantages
- The CCDF is defined over every data point without binning, which makes it preferable to the PDF for real experimental datasets.[^R0011][^R0010]
- The CCDF avoids the binning artefacts that affect distribution fitting of discrete event data.[^R0010]
- The CCDF of event sizes is derived from the probability density and is used to compare trends across experiment sets.[^R0011]

### Scaling
- For a PDF with exponent tau, the CCDF scales with exponent alpha = tau minus one.[^R0011]

# Equations
- $C(S) = P(S \geq S_{set}) = D \int_{S_{set}}^{\infty} P(S)\, dS$, where $C(S)$ is the CCDF, $S$ is event size, $S_{set}$ is a threshold size, $P(S)$ is the probability density of event size, and $D$ is a normalisation prefactor.[^R0010]
- $C(S) = P(x \geq S)$, where $x$ is a random value drawn from the data and $S$ is a given size.[^R0011]
- $C(S) \propto S^{-\alpha}$ with $\alpha = \tau - 1$, where $\alpha$ is the CCDF decay exponent and $\tau$ is the PDF exponent.[^R0011]

# Related concepts

- [power-law scaling](/plasticity/power-law-scaling.md)
- [dislocation avalanche](/plasticity/dislocation-avalanche.md)
- [maximum likelihood estimation](/testing_characterisation/maximum-likelihood-estimation.md)
- [power law distribution](/plasticity/power-law-distribution.md)

[^R0010]: Intermittent microplasticity in the presence of a complex microstructure (2022), p. 16
[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 14, 15, 39
