---
type: Equipment
title: progressive die
description: A progressive die is a multi-station tooling set in which the strip advances through successive punch-die stations, each performing one operation, to produce a complete part.
tags:
- progressive die
- multi-station die
- die set
- stamping
- blanking
- piercing
sources:
- id: R0139
  resource: /references/R0139.md
  title: 'Chapter 17: Cold Forming Metal Sheet (Modern Metalworking)'
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0154
  resource: /references/R0154.md
  title: 'TriparTech: Progressive Dies & Progressive Die Stamping'
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A progressive die contains all the cutting and forming dies needed to make a complete part, lined up in order within one die. The strip advances between stations, and each station performs one operation, so the part is built up through successive stages. It is mounted in a die set in a reciprocating press.

# Key facts

### Structure and operation
- The die has all cutting and forming dies needed for a complete part arranged in order [^R0139]
- It consists of two or more sets of punches and dies mounted in tandem [^R0152]
- Each station performs only one operation, so multiple operations use two or more stations, for example blanking at one station and piercing at another [^R0403]
- Each stage cuts a portion of the blank but leaves small connections so the strip can transfer to the next stage [^R0139]
- Separate stations are used for each operation, and idle stations may be added to strengthen the die and allow future modifications [^R0402]
- The die components are mounted in a die set, a heavy steel upper and lower plate aligned by precision guide pins [^R0154]
- A stripper plate prevents the metal from sticking to the punch during blanking and punching [^R0139]

### Comparison with compound dies
- Compound dies combine several processes sequentially in a single ram stroke, such as blanking then piercing a washer in one stroke [^R0152]

### Cost
- Die cost ranges from under $10,000 to hundreds of thousands of dollars and depends mainly on part size and complexity [^R0154]
- Small, narrow or closely spaced features can lack die clearance, requiring extra stations and raising die cost [^R0154]

### Press force
- The press force for a progressive die is the greater of the blanking force or piercing force [^R0403]

# Equations
- $F_{press} = \max(F_{blanking}, F_{piercing})$, where $F_{press}$ is the press force required for the progressive die, $F_{blanking}$ is the blanking force, and $F_{piercing}$ is the piercing force [^R0403]

# Practical guidance
- Add idle stations to strengthen the die and allow future modifications [^R0402]
- Expect extra stations and higher die cost when features are small, narrow or closely spaced and lack die clearance [^R0154]

# Related concepts

- [blanking](/tooling_equipment/blanking.md)
- [piercing](/tooling_equipment/piercing.md)
- [compound die](/tooling_equipment/compound-die.md)
- [die set](/tooling_equipment/die-set.md)
- [progressive die stamping](/tooling_equipment/progressive-die-stamping.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [strip layout design](/tooling_equipment/strip-layout-design.md)
- [die block](/tooling_equipment/die-block.md)

[^R0139]: Chapter 17: Cold Forming Metal Sheet (Modern Metalworking) (), p. 5
[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 15, 16
[^R0154]: TriparTech: Progressive Dies & Progressive Die Stamping (2018), p. 1, 2
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 99
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 204
