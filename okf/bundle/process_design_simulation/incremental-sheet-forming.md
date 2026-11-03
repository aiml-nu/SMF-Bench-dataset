---
type: Process
title: incremental sheet forming
description: Incremental sheet forming is a die-less process in which a small CNC-guided tool progressively deforms a clamped sheet along a toolpath, suited to small batches and prototypes but limited by slow forming and geometric accuracy.
tags:
- incremental sheet forming
- dieless forming
- single point incremental forming
- formability
- geometric accuracy
- small batch
sources:
- id: R0079
  resource: /references/R0079.md
  title: In-situ springback compensation in incremental sheet forming
- id: R0142
  resource: /references/R0142.md
  title: Digital Sheet Metal Forming (Figur overview slides)
- id: R0265
  resource: /references/R0265.md
  title: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming
- id: R0269
  resource: /references/R0269.md
  title: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach
- id: R0270
  resource: /references/R0270.md
  title: Forming Strategies for Robotic Incremental Sheet Forming
- id: R0292
  resource: /references/R0292.md
  title: 'Numerical assessment of residual formability in sheet metal products: Towards design for sustainability'
- id: R0323
  resource: /references/R0323.md
  title: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0438
  resource: /references/R0438.md
  title: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
- id: R0494
  resource: /references/R0494.md
  title: 'The technology of Incremental Sheet Forming: A brief review of the history'
- id: R0534
  resource: /references/R0534.md
  title: 'Sustainability issues in sheet metal forming processes: an overview'
- id: R0536
  resource: /references/R0536.md
  title: 'A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes'
- id: R0537
  resource: /references/R0537.md
  title: Exergy analysis of incremental sheet forming
- id: R0541
  resource: /references/R0541.md
  title: 'The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes'
- id: R0545
  resource: /references/R0545.md
  title: 'Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Incremental sheet forming (ISF) is a die-less sheet forming process in which a small tool, typically hemispherical and moved by a CNC machine or robot, locally and progressively deforms a clamped blank along a toolpath. The final shape is set by the tool movement rather than a full die [^R0270][^R0494]. The process builds the part in horizontal slices or layers [^R0405][^R0405].

# Key facts

### Process principle
- The sheet is clamped between fixtures and a simple forming tool on a CNC controller is placed on the top surface; no external pressure or dies are used for deformation [^R0405].
- The tool tip moves in a horizontal plane, then steps down vertically by a set step size; the sequence repeats until the required geometry is reached, similar in principle to layered rapid prototyping [^R0405][^R0405][^R0541].
- Because there is no workpiece rotation, X and Y can be controlled independently, allowing asymmetric shapes (asymmetric incremental sheet forming) [^R0494][^R0269].
- The process needs three main elements: a sheet blank, a hemispherical-end forming tool, and a CNC machine or robot [^R0405].
- Variants include single point, two point, double-sided, spinning, shear forming, flow forming, counter-tool and water jet incremental forming [^R0405][^R0473][^R0079][^R0269].

### Advantages
- Eliminates expensive dies, reducing tooling cost; suited to prototypes, low-volume production and parts for old machinery [^R0405].
- Tooling lead time is zero days, whereas zinc die sets take several weeks [^R0545][^R0545].
- Gives high process flexibility, relatively low hardware cost and quick design changes; parts can be made directly from a CAD file [^R0537][^R0405].
- Runs on conventional, often existing, CNC milling machines [^R0494][^R0438].
- Forming forces are low, so dies (if used) can be low cost and forces in the material are minimal [^R0323][^R0405].
- Allows higher strain levels and improved formability compared with conventional stamping [^R0536][^R0534].
- Local deformation can reduce lubrication problems [^R0534].
- Process is at least two orders of magnitude cheaper and less energy-intensive for small batches, according to one paper [^R0270].
- Does not use forming dies and is reported to save as much as 10% of material [^R0405].
- Almost inhibits strain localisation when cold recycling sheet metal [^R0292].

### Limitations
- Slow forming: typical production rate is 0.1 to 1 parts per hour including preparation and removal [^R0545][^R0545]; typical production times are minutes to hours per product [^R0494]; a single part takes longer than conventional stamping [^R0405].
- Low geometric accuracy from tool compliance, step errors, springback and force spreading through the sheet, which limits industrial adoption [^R0079][^R0438][^R0142][^R0265].
- Springback of about 1 mm was observed in an incrementally formed cup (140 mm length, 25 mm depth, 1.5 mm aluminium, 30 mm punch) [^R0323].
- Sheet thinning and surface scratching by the tool [^R0438]; wall thickness reduces considerably and is set by process characteristics rather than controlled directly [^R0494].
- Poor surface quality, limited adoption and trimming yield of 15% for ISF cones versus 65% average for car stamping parts [^R0541][^R0541].
- Commercial use is mainly limited to small-batch manufacturing; not competitive at car-industry volumes [^R0405][^R0545].
- Single point variant has poor consistency and cannot form complex shapes; dual ball tool needs 6 to 12 or more axes and is difficult to program [^R0142].
- Single point variant with a backing or faceplate limits flexibility compared with two-sided variants [^R0269].

### Process parameters and performance
- Forming force increases with sheet thickness, wall angle and step size and is mostly unaffected by feed rate, tool shape and tool diameter [^R0405].
- Formability is most strongly influenced by temperature and wall angle, followed by tilt angle, sheet thickness and step size; it increases with temperature and tilt angle and decreases with larger step size [^R0405].
- Geometrical accuracy improves with smaller tool diameter and smaller step sizes; increasing sheet thickness causes more bending and reduces dimensional accuracy [^R0405].
- Lower tool diameter shrinks the plastic deformation zone and increases forming time; a higher feed rate speeds the process up [^R0405].
- Increasing sheet thickness raises deformation energy and forming force [^R0405].
- Increasing feed rate from 2000 to 3000 mm/min raised sheet forming power by 135% but reduced total energy consumption by 62.21% [^R0405].
- Forming time and energy are both directly proportional to machine time [^R0405].
- Electricity use is largely independent of tool speed and step size; baseload power and forming time dominate energy use [^R0541][^R0541].
- Largest incremental forming machine power identified in the literature is 3 kW, while the case study machine had a baseload of 0.7 kW [^R0541][^R0541].
- Six-axis robots consume less energy than CNC milling machines because they move faster, while CNC lathes are faster than CNC mills but only make circular symmetric geometries [^R0405][^R0405].
- Typical single-point spindle speeds are 200 to 800 rpm with linear tool motion of 300 to 3000 mm/min [^R0358].
- Feed rate on the CNC machine is the actual process speed limit; high speed tests went up to 1200 m/min versus about 10 m/min conventional [^R0536].
- Hybrid stretch and incremental forming can reduce thinning by approximately 300 percent compared with ISF alone at the same depth [^R0358]; it also reduces processing time and improves thickness uniformity [^R0438].
- Warm ISF of AZ31B magnesium showed maximum formability at 250 C [^R0536][^R0534].
- Laser assisted local heating reduces stress and springback; partially cut-out blanks may give more accurate parts [^R0536].
- Double-sided ISF case study: forming depth 0.475 m, bilateral profile tolerance ±1 mm, Ra below 30 µm, maximum tool speed 5 m/min, maximum wall angle 90 degrees [^R0545].
- Lubrication improves surface quality [^R0438]. Example trial used a 10 mm tool tip, circular path with 0.5 mm step and 50 mm/s tool speed on 1 mm AA6022 and DDQ steel with oil-based lubricant [^R0537].
- Energy: a hydraulic blank holder running continuously draws power throughout; a passive blank holding system could remove this draw [^R0541]. ISF press electricity is largely independent of forming mode or material, so higher tool speed and larger step size are key to saving electricity [^R0541].
- Energy and environment: for only a few parts (less than about 30) ISF can save significant energy because it needs no die-set [^R0541]. Incremental forming is environmentally advantageous for prototyping and small runs, but conventional forming with cast iron dies becomes better above about 200 parts in the machine-level analysis [^R0537][^R0537].
- Lower loads than stamping but much longer cycle time, so total energy comparison is not automatically favourable [^R0534][^R0534].
- Forming time model: see equation below. Notes disagree on whether ISF energy is favourable: one source says it saves energy for small volumes [^R0541], while another says total energy is not automatically favourable [^R0534].

### Background
- Developed in Japan in 1994 to meet automotive needs [^R0405].
- Combined with Industry 4.0 technologies (AI, IoT, deep learning, blockchain) it is treated as a flexible manufacturing system that improves productivity and sustainability [^R0405].
- ISF is well suited to non-symmetrical products because it requires minimum tooling cost [^R0405].
- Has been a prominent forming technique since the end of the 20th century and is similar in some respects to metal spinning [^R0269].

# Equations
- Forming time (hours) for ISF, from a postulated model validated against literature data with a ±25% error band [^R0541][^R0541]: $t_{form} \approx 3.03 \cdot \frac{h}{s} \cdot \frac{\sqrt{X}}{v}$, where $t_{form}$ is forming time (h), $3.03$ is a dimensionless constant $k$, $h$ is part depth (m), $s$ is tool vertical step (m), $X$ is part area (m²) and $v$ is tool speed (m/h) [^R0541].

# Practical guidance
- Use ISF for small batches, prototypes and complex or non-symmetrical parts where die cost would dominate [^R0405][^R0405][^R0358].
- Use smaller tool diameter and smaller step sizes to improve geometric accuracy [^R0405].
- Increase feed rate to speed forming, noting the trade-off in power and energy [^R0405].
- Consider lubrication, warm forming or a hybrid stretch-incremental approach to improve surface quality, formability or thickness uniformity [^R0438][^R0536][^R0358].

# Related concepts

- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [springback](/springback_residual/springback.md)
- [two point incremental forming](/process_design_simulation/two-point-incremental-forming.md)
- [tool path](/process_design_simulation/tool-path.md)
- [forming force](/process_design_simulation/forming-force.md)
- [formability](/formability_failure/formability.md)
- [step size](/process_design_simulation/step-size.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [double-sided incremental forming](/tooling_equipment/double-sided-incremental-forming.md)
- [digital sheet forming](/process_design_simulation/digital-sheet-forming.md)
- [duplex incremental forming](/process_design_simulation/duplex-incremental-forming.md)

[^R0079]: In-situ springback compensation in incremental sheet forming (2019), p. 1, 3
[^R0142]: Digital Sheet Metal Forming (Figur overview slides) (2022), p. 10, 11
[^R0265]: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming (2019), p. 1, 2
[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 1, 2
[^R0270]: Forming Strategies for Robotic Incremental Sheet Forming (2022), p. 1, 2
[^R0292]: Numerical assessment of residual formability in sheet metal products: Towards design for sustainability (2016), p. 1
[^R0323]: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes (2012), p. 3, 4, 20, 21, 22, 23
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 11, 12, 14
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 18, 21, 22, 35, 49, 67, 68, 69, 71, 112, 113, 126, 130, 263, 275, 280, 281
[^R0438]: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components (2018), p. 5, 6
[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 2
[^R0494]: The technology of Incremental Sheet Forming: A brief review of the history (2010), p. 3, 16, 17
[^R0534]: Sustainability issues in sheet metal forming processes: an overview (2011), p. 8, 9, 10
[^R0536]: A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes (2012), p. 5, 6
[^R0537]: Exergy analysis of incremental sheet forming (2012), p. 1, 2, 5
[^R0541]: The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes (2017), p. 3, 4, 10, 14, 15, 17, 19
[^R0545]: Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming (2020), p. 3, 4, 8
