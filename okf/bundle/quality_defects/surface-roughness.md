---
type: Property
title: surface roughness
description: Surface roughness is the fine-scale height texture of a surface (Ra, Rq, Rz, Rp and related parameters) that controls real contact area, friction, wear, lubricant retention and friction noise in contact and forming.
tags:
- surface roughness
- friction
- tribology
- sheet metal forming
- asperity
- lubrication
sources:
- id: R0020
  resource: /references/R0020.md
  title: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
- id: R0029
  resource: /references/R0029.md
  title: 'Interface modeling: friction and wear'
- id: R0074
  resource: /references/R0074.md
  title: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves
- id: R0146
  resource: /references/R0146.md
  title: Rapid Freeform Sheet Metal Forming Technology (RAFFT)
- id: R0272
  resource: /references/R0272.md
  title: Tool path planning for hole-flanging process using single point incremental forming
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
- id: R0461
  resource: /references/R0461.md
  title: Surface modification to improve friction and galling properties of forming tools
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
- id: R0474
  resource: /references/R0474.md
  title: Galling phenomena in metal forming
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
- id: R0495
  resource: /references/R0495.md
  title: Process design for multi-stage stretch forming of aluminium alloy aircraft skin
- id: R0514
  resource: /references/R0514.md
  title: Criteria for Predicting Skid Line by Simulation
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Surface roughness is the fine-scale height texture of a surface, including asperity height and spatial arrangement, typically described statistically by parameters such as Ra (centre-line average) and Rq (root mean square). It governs real contact area, and therefore friction, wear, lubricant retention and friction noise. In sheet metal forming it is relevant both to the roughness of formed parts and to the roughness of sheet and tool surfaces.

# Key facts

### Parameters and measurement
- Ra is the mean absolute height deviation and Rq the root mean square height deviation over the sampling length [^R0025]; Ra is the most common parameter and is hardly affected by scratches [^R0459][^R0025].
- Rp, the average depth from the top of the profile, represents lubricant storage space and correlated best with friction among parameters tested; equal Ra and Rz with different Rp can behave significantly differently in press forming [^R0459].
- Rz (mean peak to valley height) was found more useful than other indicators in one incremental forming study [^R0492][^R0495].
- Rt and peak count also characterise sheet topography [^R0459][^R0486].
- 3D features such as randomness and closed void fraction (for EDT surfaces) can dominate friction, so Ra alone may be insufficient [^R0486].
- Contact profilometry is sensitive to vibration, can scratch the surface and is slow, so it is unsuitable for online measurement [^R0550].
- Absolute roughness measurement accuracy is about 10% under ideal conditions, with better repeatability using the same equipment [^R0459].
- Roughness and waviness can be separated with a Gaussian filter after removing part shape with a degree-7 polynomial [^R0550].

### Friction and lubrication
- Friction increases with roughness in some tests: a higher roughness level gave a higher punch force [^R0459], and measured friction force decreased linearly with rms roughness in n-pentanol vapour lubrication [^R0020].
- Friction at boundary lubrication increases with roughness for aluminium but decreases slightly with roughness for steel [^R0459].
- For steel, the midpoint of the Stribeck curve is proportional to the square of mean roughness depth and the curve shifts with roughness; differences between materials largely disappear when plotted against roughness-corrected parameter H* [^R0459].
- Roughness flattens during friction testing, faster for rougher materials and at higher pressures [^R0459].
- In steel deep drawing, higher roughness raises punch force only when lubricant is sufficient; with poor lubrication the influence is reduced [^R0459].
- Lubricant pockets can supply reserved lubricant during forming because films rarely spread uniformly under high pressure [^R0473].
- Die roughness significantly affects the coefficient of friction in draw bead tests of DP600 steel [^R0473].
- Lower Ra does not necessarily give lower friction when surface randomness differs [^R0486].

### Wear, galling and contact
- Rough surfaces with sharp asperities cause greater wear, particularly in the initial sliding phase [^R0023].
- Smoother surfaces with adhesion and debris amplify high-frequency friction fluctuations, whereas rougher surfaces disperse contact and reduce them [^R0023].
- Increased roughness intensifies asperity impacts, producing louder, higher-frequency noise, although rougher surfaces can sometimes suppress high-frequency squeal [^R0023].
- Both friction coefficient and galling tendency decrease as tool surface roughness decreases [^R0461][^R0474]. The finest polish (Ra 0.05 µm) gave a friction coefficient of about 0.15 and almost complete protection against stainless steel transfer, while Ra 0.4 and 0.25 µm gave initial friction around 0.4 and almost instantaneous transfer [^R0461].
- Polishing is effective but economically limited [^R0474].
- Rougher profiles reach only partial contact under the same normal displacement, while smoother ones reach full contact [^R0024].
- Interfacial stiffness is higher for smoother surfaces than for rougher ones [^R0074]; higher roughness gave lower interface stiffness [^R0074].
- Even highly polished surfaces have some roughness that affects load transmission [^R0029].
- Plastic deformation increases roughness in unconstrained material, while blankholder clamping smooths it [^R0459]. Truly smooth engineering surfaces are extremely rare [^R0025].

### Sheet forming and skin pass
- Roughness is imposed by the skin pass mill, and skin pass reduction (typically about 1%) also changes yield stress and hardening coefficient n in steel [^R0459].
- Steel roughness grades are characterised by Ra; across four grades Ra ranged from about 0.8 to 3.5 µm and Rt from about 4.9 to 20 µm [^R0459].
- Roughness and waviness affect paint appearance and frictional and wear behaviour [^R0486]. Roughness above 1.5 mm causes blanks to fret and worsens paint appearance [^R0486].
- Roughness increases uniformly at small strain, then harmonic waves appear and some grow into deep valleys before necking [^R0456]. Significant roughening after first-stage strain above 0.077 indicates onset of orange peel [^R0495].
- Skid line severity correlates with roughness: 0.6 µm or less invisible, 0.6 to 0.9 µm slightly visible, above 0.9 µm clearly visible; the original AL6061-T6 sheet had Ra 0.21 µm [^R0514].

### Incremental and single point forming
- Roughness of incrementally formed parts is a key weakness of the process and a challenge for industrial use [^R0405][^R0550].
- Roughness increases as tool diameter decreases [^R0405], as forming wall angle increases from 60 to 68 degrees in one study [^R0405], and with large vertical step increments and higher sheet-to-tool relative velocity [^R0492].
- Roughness decreases as spindle speed increases [^R0405], although another study reported roughness rising 40–45% with spindle speed and 30–35% with step depth [^R0405]. These findings disagree on the effect of spindle speed.
- Roughness decreases as sheet thickness and step size decrease [^R0405]. Sheet thickness was reported as the dominant effect because increased force raises friction [^R0405].
- Rolling tools with ball points gave the best surface quality among tool types studied [^R0405].
- A profile tool path leaves straight-line scars, whereas a spiral path does not [^R0405]. Conventional tool direction causes material peeling, while climb direction gives an orange-peel effect; conventional direction was severely worse for titanium [^R0405].
- Lubrication is crucial for good surface quality [^R0405]. Soft cushion material in micro multipoint forming severely deteriorates surface quality [^R0405].
- Coated tools give better finish due to lower friction [^R0405].
- Pitch size, tool radius and draw angle together determine roughness [^R0492].
- In heat-assisted SPIF of Ti6Al4V, Ra ranged from about 0.5 to 1.6 µm, higher at higher temperature and steeper wall angles [^R0550].
- Choosing step size and tool speed appropriately reduces hole flange roughness [^R0272].

# Practical guidance
- Use polished tool surfaces to reduce galling and friction, within economic limits [^R0461][^R0474].
- Provide adequate lubrication; roughness-driven friction increases are reduced with good lubrication [^R0405][^R0459].
- In incremental forming, use small step sizes and thin sheet, spiral tool paths, ball-point rolling tools, coated tools and climb tool direction to reduce roughness [^R0405][^R0492][^R0272].
- Avoid roughness above 1.5 mm in blanks where paint appearance matters [^R0486].

# Related concepts

- [lubrication](/tribology/lubrication.md)
- [tool path](/process_design_simulation/tool-path.md)
- [real contact area](/tribology/real-contact-area.md)
- [step size](/process_design_simulation/step-size.md)
- [galling](/tribology/galling.md)
- [friction-induced noise](/tribology/friction-induced-noise.md)
- [contact pressure](/tribology/contact-pressure.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [stribeck curve](/tribology/stribeck-curve.md)
- [mixed lubrication](/tribology/mixed-lubrication.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [orange peel](/quality_defects/orange-peel.md)

[^R0020]: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction (2021), p. 6, 10
[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 9, 11, 24, 26
[^R0024]: A variational method to wear with embedded roughness (2025), p. 2, 11
[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 29, 30
[^R0029]: Interface modeling: friction and wear (2009), p. 18, 24
[^R0074]: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves (2008), p. 5, 6, 7
[^R0272]: Tool path planning for hole-flanging process using single point incremental forming (2024), p. 7
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 29, 42, 51, 53, 54, 69, 259, 266, 282
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 318, 319
[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 21, 22, 27, 48, 49, 65, 67, 75, 76, 88, 100, 140, 141, 146
[^R0461]: Surface modification to improve friction and galling properties of forming tools (2006), p. 6, 7
[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 2, 4, 22, 24, 28
[^R0474]: Galling phenomena in metal forming (2021), p. 1, 10
[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 5, 26
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 10, 11, 24
[^R0495]: Process design for multi-stage stretch forming of aluminium alloy aircraft skin (2010), p. 3
[^R0514]: Criteria for Predicting Skid Line by Simulation (2017), p. 8, 19
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 69, 79, 82, 83
