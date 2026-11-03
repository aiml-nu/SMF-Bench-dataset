---
type: Property
title: geometric accuracy
description: Degree to which a formed sheet part matches its intended or target shape, a key limitation of incremental sheet forming.
tags:
- incremental sheet forming
- accuracy
- springback
- tool path
- dimensional fidelity
sources:
- id: R0270
  resource: /references/R0270.md
  title: Forming Strategies for Robotic Incremental Sheet Forming
- id: R0272
  resource: /references/R0272.md
  title: Tool path planning for hole-flanging process using single point incremental forming
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Geometric accuracy is the degree to which a formed part matches its target or intended shape. In incremental sheet forming (ISF), low geometric accuracy is the main obstacle to wider industrial use. It is strongly influenced by tool path and tool intrusion depth.

# Key facts

### Main limitation and influencing factors
- Low geometric accuracy is the main obstacle to wider industrial use of incremental sheet forming; accuracy is affected by material property, forming tool and geometric shape [^R0270].
- Tool path generation influences the geometric accuracy of parts formed by single point incremental forming (SPIF) [^R0272].
- Intrusion depth affects the springback and springforward behaviour: higher intrusion depth leads to springforward, while lower intrusion depth leads to springback, both affecting geometric accuracy [^R0272].

### Required accuracy
- Required accuracy should be defined for each design; for a wheel hub, a geometric accuracy of 2 mm was judged acceptable [^R0270].

### Improvement methods
- Dimensional fidelity of ISF parts is poor in SPIF and is improved by supporting dies, tool path compensation and hybrid tools [^R0405].
- Tool path compensation can improve geometrical accuracy in polymer ISF, and a macro-micro hybrid tool change reduces geometrical deviation for implants [^R0405].
- Donut-shaped tools prevent contact between the tool tip and the formed part, improving geometrical accuracy and formability [^R0405].

# Practical guidance
- Define the acceptable geometric accuracy for each design before forming; a 2 mm tolerance was judged acceptable for a wheel hub [^R0270].
- Generate the tool path with care, since it strongly influences accuracy in SPIF [^R0272].
- Use tool path compensation, supporting dies, hybrid tools or donut-shaped tools to improve accuracy [^R0405].

# Related concepts

- [springback](/springback_residual/springback.md)
- [tool path](/process_design_simulation/tool-path.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [deviation analysis](/testing_characterisation/deviation-analysis.md)
- [springforward](/springback_residual/springforward.md)
- [two point incremental forming](/process_design_simulation/two-point-incremental-forming.md)

[^R0270]: Forming Strategies for Robotic Incremental Sheet Forming (2022), p. 1, 2, 9
[^R0272]: Tool path planning for hole-flanging process using single point incremental forming (2024), p. 2, 7
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 28, 41
