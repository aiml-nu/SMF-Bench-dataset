---
type: Property
title: bauschinger effect parameter
description: A normalised dimensionless measure of Bauschinger softening, comparing the strength drop on load reversal to the flow strength at the reversal point.
tags:
- bauschinger effect
- reverse yielding
- back stress
- flow stress
- metal forming
- dimensionless parameter
sources:
- id: R0345
  resource: /references/R0345.md
  title: Effect of Strain and Strain Rate on the Bauschinger Effect Response of Three Different Steels
- id: R0350
  resource: /references/R0350.md
  title: Study of the dynamic Bauschinger effect in Ti6Al4V by torsion experiments
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Bauschinger effect parameter is a normalised, dimensionless measure of Bauschinger softening. It compares the strength difference on load reversal with the strength at the reversal point. One formulation uses the forward flow stress and the reverse reloading yield stress, while another uses the strength at reversal minus the 0.05 pct offset compressive yield strength. [^R0345][^R0350]

# Key facts

### Definition and measurement
- The parameter is the strength at the reversal point minus the 0.05 pct offset yield strength in compression, normalised by the strength at the reversal point. [^R0345]
- A 0.05 pct offset was used for the compressive yield strength instead of the conventional 0.2 pct offset because it correlated better with the test data. [^R0345]

### Interpretation
- Larger values of the parameter indicate a larger Bauschinger effect. [^R0345]
- A smaller parameter value means a smaller Bauschinger effect. [^R0350]

### Reported values
- For Ti6Al4V the parameter was 0.087 at low strain rates and 0.114 at high strain rates. [^R0350]

# Equations
- $BE = \frac{\sigma_{\text{reversal}} - \sigma_{0.05,\text{compression}}}{\sigma_{\text{reversal}}}$, where $BE$ is the Bauschinger effect parameter, $\sigma_{\text{reversal}}$ is the flow strength at the reversal point before reversing, and $\sigma_{0.05,\text{compression}}$ is the 0.05 pct offset yield strength on compressive reversal. [^R0345]
- $\beta_\sigma = \frac{\sigma_b}{2\sigma_f} = \frac{\sigma_f - |\sigma_r|}{2\sigma_f}$, where $\beta_\sigma$ is the Bauschinger parameter, $\sigma_b$ is the back stress, $\sigma_f$ is the maximum forward flow stress, and $\sigma_r$ is the reverse yield stress on reloading. [^R0350]

# Related concepts

- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [yield strength](/plasticity/yield-strength.md)
- [offset yield strength](/testing_characterisation/offset-yield-strength.md)
- [back stress](/hardening_microstructure/back-stress.md)

[^R0345]: Effect of Strain and Strain Rate on the Bauschinger Effect Response of Three Different Steels (2005), p. 1, 2, 3
[^R0350]: Study of the dynamic Bauschinger effect in Ti6Al4V by torsion experiments (2012), p. 3, 4
