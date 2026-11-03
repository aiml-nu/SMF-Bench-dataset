---
type: Property
title: formability
description: Formability is a sheet metal's ability to be plastically shaped into a part without necking, thinning, wrinkling or fracture.
tags:
- formability
- sheet metal
- forming limits
- ductility
- incremental forming
- temperature
sources:
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
- id: R0269
  resource: /references/R0269.md
  title: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0386
  resource: /references/R0386.md
  title: Determination of the Wrinkling Limit Curve in Sheet Metal
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0415
  resource: /references/R0415.md
  title: Forming of Nickel and Cobalt Sheet Alloys
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
- id: R0423
  resource: /references/R0423.md
  title: Tensile deformation behavior of aluminum alloys at warm forming temperatures
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0433
  resource: /references/R0433.md
  title: Experimental characterization of sheet metal deformation during electro-hydraulic forming
- id: R0437
  resource: /references/R0437.md
  title: Hot stamping of ultra-high strength steel parts
- id: R0443
  resource: /references/R0443.md
  title: Formability and Damage in Electromagnetically Formed AA5754 and AA6111
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
- id: R0493
  resource: /references/R0493.md
  title: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I)
- id: R0494
  resource: /references/R0494.md
  title: 'The technology of Incremental Sheet Forming: A brief review of the history'
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
- id: R0540
  resource: /references/R0540.md
  title: Yield improvement opportunities for manufacturing automotive sheet metal components
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Formability is the ability of a metallic sheet to be plastically deformed into a shape economically and without failure, meaning fracture, necking, excessive thinning, wrinkling or tearing. It is the maximum degree of deformation a material can achieve before failure. Formability is distinct from workability (bulk forming without cracks) and from malleability (flow stress) [^R0317][^R0386][^R0412].

# Key facts

### Definition and assessment
- Formability can be determined experimentally from the maximum wall angle and forming depth reached before fracture [^R0405].
- Forming limit diagrams are used when necking is visible; fracture forming limit diagrams are used when fracture occurs without visible necking [^R0405].
- Maximum wall angle is commonly used as a formability index in incremental forming because local plastic deformation is higher than in deep drawing or stamping [^R0405].
- No single index predicts formability for all processing conditions; tensile ductility, strain-hardening exponent and anisotropy act as guides [^R0415].
- Useful ductility in forming is the amount up to the onset of necking [^R0415].
- Sheet forming limits define the unsafe zone where tearing, thinning and wrinkling occur [^R0386].
- Formability is the plastic range between yield strength and failure on the stress-strain curve [^R0485].
- Formability is fracture-limited at room temperature in magnesium sheet, and lowering flow stress at temperature delays fracture [^R0409].
- Once fracture occurs, useful formability is exhausted [^R0412].
- Room-temperature plane-strain forming limits are about 25% for aluminium alloys, 30% for AHSS and above 45% for deep drawing quality steel [^R0433]; another source gives about 25% for aluminum alloys and about 45% for aluminum-killed steels [^R0423].
- Formability increases with strain-hardening exponent n [^R0059][^R0405]; ultimate tensile strength is inversely correlated with FLC0 according to the cited literature [^R0059].
- Higher ductility and lower yield stress give better formability [^R0403].

### Intrinsic and extrinsic factors
- Intrinsic factors include microstructure, inclusions and constitutive properties; extrinsic factors include temperature, strain rate, strain path and tooling [^R0423].
- Age-hardenable alloys show greater directional effects than non-age-hardenable alloys; vacuum melting and solution annealing reduce directional effects [^R0415].
- Formability of alloy 41 was reduced by 10 to 20% after the lower-temperature anneal used for welded parts, but remained adequate [^R0415].
- Serrated yielding from dynamic strain aging reduces formability at intermediate temperatures [^R0451].
- Partially heated blanks have reduced formability in lower-temperature zones [^R0431].

### Temperature
- Formability increases with forming temperature and depends on the microstructure formed at that temperature [^R0358].
- Formability improves with temperature because yield and tensile strength fall while ductility rises [^R0403].
- Magnesium room-temperature formability is limited by few slip systems and strong texture, but improves strongly near 200 C as prismatic and pyramidal slip activate [^R0358][^R0416].
- For magnesium AZ31, the forming limit rises with temperature; between 20 and 100 C cleavage cracks appear and above 150 C fibre cracks appear [^R0405].
- Titanium alloy formability increases with temperature and typically decreases with strain rate in the lower temperature region [^R0502]; Ti-6Al-4V reached higher strains at 400 C than at room temperature [^R0502].
- Alloy 718 fracture changes from ductile microvoid coalescence at 20 C to intergranular or crystalline fracture at 700 C, with less ductility at 1000 C [^R0451].
- For 22MnB5 hot stamping, 700 C gave better formability than 850 C because of higher work-hardening exponent and total elongation [^R0437].
- A temperature drop in the flange reduces formability by increasing drawing resistance; cooling potential cracking areas nearly tripled drawing depth [^R0437].
- Higher stamping speeds from servo presses reduce contact time and temperature drop, improving formability [^R0437]. Hot blank formability improves with higher temperature, lower contact and faster stamping [^R0437].

### Incremental sheet forming
- Formability is studied as a function of tool diameter, step size and forming speed, characterized by an index and polar effective plastic strain [^R0405].
- Formability decreases as feed rate decreases [^R0405]; one study reports the opposite effect of friction, so friction effects are reported as conflicting .
- Formability increases with sheet thickness [^R0405][^R0492]; the thinner-sheet trend is also reported in [^R0492].
- A smaller tool radius or tool diameter increases formability [^R0405][^R0492].
- Formability increases with higher sheet-to-tool relative velocity, at the cost of higher surface roughness [^R0492].
- Formability decreases with larger increment step size [^R0492].
- Increasing tilt angle lowers the relative wall angle and raises the forming limit [^R0405].
- Increasing the number of passes is an effective way to improve formability [^R0405].
- Friction effects are reported as conflicting: one source states that increasing tool-sheet friction reduces formability significantly, while another reports that friction improves it .
- The strain-hardening exponent n and strength coefficient k have the highest influence on formability in ISF, and a higher hardening coefficient gives higher formability .
- Micro-scale forming reached only 41.8 degrees maximum wall angle, far below macro scale; distilled water lubrication improved micro formability [^R0405]. Buckling failure was observed in micro-scale cone forming but not at macro scale [^R0405].
- In hot ISF of Ti-6Al-4V, a 70 degree wall angle was achieved at 900 C with 0.5 mm step down and 1000 mm/min feed; a 1 mm step down reduced the reachable angle [^R0405].
- Incremental sheet forming can raise formability well above the common forming limit curve, enabling shapes not possible by simple stretching because no material is drawn in from a blankholder area [^R0494].
- In two-sided ISF, local support and superimposed pressure at an optimal shifting angle and force improved formability [^R0269].

### Lubrication and tooling
- Lower friction reduces thinning at the punch profile radius but can increase flange wrinkling; Teflon was a superior lubricant over 100-300 C [^R0403].
- Addendum and draw bead designs change material flow and improve formability, but can enlarge the gripping area and increase yield losses [^R0540].

### Magnesium and aluminium context
- Magnesium sheet is generally rolled at 300 to 450 C because it cannot be finished cold like aluminium and steel [^R0416].
- Poor formability of aluminium alloys is a major barrier to automotive use [^R0443][^R0433].

# Equations
- Sinusoidal law for final sheet thickness at wall angle $\phi$: $t_f = t_i \sin(90^\circ - \phi) = t_i \cos\phi$, where $t_f$ is the final thickness, $t_i$ the initial thickness and $\phi$ the wall angle; used to estimate the maximum wall angle at fracture [^R0405].

# Practical guidance
- Use smaller tool diameters, higher feed-to-speed relative velocity, smaller step sizes and more passes to improve incremental forming formability [^R0405][^R0492].
- Raise forming temperature to increase ductility, for magnesium near 200 C and for titanium and aluminium as noted, and keep flange temperature from dropping [^R0358][^R0437][^R0502].
- Use lubrication to reduce thinning, recognising the trade-off with flange wrinkling [^R0403][^R0405].

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [ductility](/formability_failure/ductility.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [necking](/formability_failure/necking.md)
- [flow stress](/plasticity/flow-stress.md)
- [friction](/tribology/friction.md)
- [yield strength](/plasticity/yield-strength.md)
- [wall angle](/formability_failure/wall-angle.md)
- [temperature](/rate_temperature/temperature.md)
- [step size](/process_design_simulation/step-size.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)

[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 19
[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 4, 7
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 139, 140
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 1, 7, 9
[^R0386]: Determination of the Wrinkling Limit Curve in Sheet Metal (2023), p. 1, 2
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 45, 50, 51
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 57, 58, 59, 60, 61, 71, 83, 84, 265, 282
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 28
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 13
[^R0415]: Forming of Nickel and Cobalt Sheet Alloys (2006), p. 2, 4
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 2, 3
[^R0423]: Tensile deformation behavior of aluminum alloys at warm forming temperatures (2003), p. 1
[^R0431]: A review on hot stamping (2010), p. 14, 15
[^R0433]: Experimental characterization of sheet metal deformation during electro-hydraulic forming (2011), p. 1
[^R0437]: Hot stamping of ultra-high strength steel parts (2017), p. 7, 8
[^R0443]: Formability and Damage in Electromagnetically Formed AA5754 and AA6111 (2004), p. 2, 7
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 2, 4, 11
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 7
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 24
[^R0494]: The technology of Incremental Sheet Forming: A brief review of the history (2010), p. 15, 17
[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 2, 8, 10, 11
[^R0540]: Yield improvement opportunities for manufacturing automotive sheet metal components (2017), p. 37, 49
