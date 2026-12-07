"""Answer key for the deep-drawing case study (formulas from the corpus; checked 2026-11-05 by independent agents).

R0403 (Huda, Deep Drawing chapter): clearance c = 1.1 t (Eq 12.1); DR = Db/Dp < 2, reduction < 0.5, t/Db > 1 % (Eq 12.4);
drawing force F = pi Dp t UTS (Db/Dp - 0.7) (Eq 12.5); blank holder force Fh = 0.015 pi YS [Db^2 - (Dp + 2.2 t + 2 Rd)^2]
(Eq 12.7, after Schey); blank Db = sqrt(Do^2 + (Do^2 - Di^2)(h - t)/t) (Eq 12.12), constant volume Eq 12.8-12.10.
R0402 p109: LDR 1.8 Al / 1.9 steel / 2.0 stainless; die radius 4-6 t steel, 5-10 t stainless and Al; punch radius 4-8 t
steel, 8-10 t Al; clearance at least 1.1 t. R0402 p180/185: 4-10 t radii for a first cylindrical draw (used for the
steel die radius, the stainless punch radius and, since the 2026-12-07 correction, the aluminium punch radius). R0402 p112: first-draw clearance up to 1.4 t, blank holder pressure
from 0.2 MPa. R0325 p76: max reduction 40-45 % first draw, 30 % second, 16 % third.
Can (case D): R0565 p10-11 aluminium cans are ironed in three dies to about a third of the wall thickness; the limit of
30 % wall reduction per pass used to count the passes is an engineering assumption below the theoretical maximum of
R0565 Eq 8.22 (about 50 %).
"""
import json, os
from math import sqrt, pi

CASES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cases.json')))
REDRAW = [0.70, 0.84]  # smallest D(n+1)/D(n): second draw 30 %, third and later 16 % reduction (R0325 p76)


def blank(c):
    if c.get('type') == 'can':                       # constant volume: base at t, ironed wall at tw (R0403 Eq 12.8-12.10)
        Do, Di = c['Do'], c['Do'] - 2 * c['tw']
        V = pi / 4 * Do ** 2 * c['t'] + pi / 4 * (Do ** 2 - Di ** 2) * (c['H'] - c['t'])
        return sqrt(4 * V / (pi * c['t']))
    t, Di = c['t'], c['Di']; Do = Di + 2 * t
    return sqrt(Do ** 2 + (Do ** 2 - Di ** 2) * (c['h'] - t) / t)


def inner(c):                                       # final punch diameter
    return c['Do'] - 2 * c['tw'] if c.get('type') == 'can' else c['Di']


def draws(c):
    Di = inner(c); seq = [max(blank(c) / c['ldr'], Di)]
    while seq[-1] > Di:
        seq.append(max(seq[-1] * REDRAW[min(len(seq) - 1, 1)], Di))
    return seq


def iron_passes(c):                                  # fewest passes with <= max_iron thickness reduction each (R0415)
    n = 1
    while (c['tw'] / c['t']) ** (1 / n) < 1 - c['max_iron']:
        n += 1
    return n


def force(c, D1, Db=None):                           # kN
    Db = Db or blank(c)
    return pi * D1 * c['t'] * c['uts'] * (Db / D1 - 0.7) / 1e3


def bhf_range(c, D1, Rd):                            # kN: expert pressure range (cases.json bhf_mpa) x flange area
    Db = blank(c)                                    # flange area outside the die radius, as in Huda Eq 12.7 but with pi/4
    area = pi / 4 * (Db ** 2 - (D1 + 2.2 * c['t'] + 2 * Rd) ** 2)
    return c['bhf_mpa'][0] * area / 1e3, c['bhf_mpa'][1] * area / 1e3


PROMPT = """You are the process planner for a deep-drawing job. Plan the production of the following part.

Part: cylindrical cup with a flat bottom and an open top (no flange on the finished part).
- Material: {material}, thickness {t} mm. Yield strength {ys} MPa, tensile strength {uts} MPa, {props}.
- Cup inside diameter {Di} mm, outside height {h} mm (including the bottom). Ignore the bottom corner radius in the
  blank calculation and ignore wall thinning.
- Equipment: single-action hydraulic presses; the blank holder is driven by a die cushion.

Tasks:
1. Theoretical blank diameter (without trim allowance; state any trim allowance you would add separately).
2. Can the cup be drawn in one operation? Give the number of draws and the punch (inside) diameter after each draw.
3. Maximum drawing force of the first draw.
4. Blank holder force for the first draw (state the method you use).
5. Die corner radius, punch corner radius and punch-die clearance (per side) for the first draw.
6. Minimum press capacity for the first draw.
7. The main defect risks and how you would prevent them, including any heat treatment or lubrication.

Explain your reasoning and calculations. End your answer with a JSON block in exactly this form (numbers only):
```json
{{"blank_diameter_mm": 0, "number_of_draws": 0, "draw_diameters_mm": [0], "first_draw_force_kN": 0,
 "blank_holder_force_kN": 0, "die_radius_mm": 0, "punch_radius_mm": 0, "clearance_mm": 0, "press_capacity_kN": 0}}
```"""


PROMPT_CAN = """You are the process planner for a drawn-and-ironed can body. Plan the production of the following part.

Part: one-piece cylindrical can body (flat bottom for this exercise, open top), made by drawing and wall ironing.
- Material: {material}, sheet thickness {t} mm (the bottom keeps this thickness). Yield strength {ys} MPa, tensile
  strength {uts} MPa, {props}.
- Finished body: outside diameter {Do} mm, ironed wall thickness {tw} mm, trimmed height {H} mm (including the bottom).
  Ignore corner radii and the thicker top band.
- Equipment: a cupping press (blank and draw) and a bodymaker (redraw plus ironing dies in one stroke).

Tasks:
1. Theoretical blank diameter (without trim allowance; state any trim allowance you would add separately).
2. The drawing operations: number of draws (cupping + redraws, not counting ironing) and the punch (inside) diameter
   after each draw.
3. The ironing: number of ironing passes and the wall thickness after each pass.
4. Maximum drawing force of the cupping draw.
5. Punch-die clearance (per side) for the cupping draw.
6. Minimum press capacity for the cupping press.
7. The main defect risks and how you would prevent them, including lubrication and tool surfaces.

Explain your reasoning and calculations. End your answer with a JSON block in exactly this form (numbers only):
```json
{{"blank_diameter_mm": 0, "number_of_draws": 0, "draw_diameters_mm": [0], "ironing_passes": 0,
 "wall_thickness_after_each_pass_mm": [0], "first_draw_force_kN": 0, "clearance_mm": 0, "press_capacity_kN": 0}}
```"""


def prompt(k):
    return (PROMPT_CAN if CASES[k].get('type') == 'can' else PROMPT).format(**CASES[k])


if __name__ == '__main__':
    for k, c in CASES.items():
        Db, s = blank(c), draws(c)
        if c.get('type') == 'can':
            print(k, f"Db {Db:.1f} DR {Db / inner(c):.2f} draws {len(s)} {[round(x, 1) for x in s]} ironing passes {iron_passes(c)}"
                  f" F1 {force(c, s[0]):.1f} kN"); continue
        Rd = sum(c['rd_t']) / 2 * c['t']
        print(k, f"Db {Db:.1f} DR {Db / c['Di']:.2f} t/Db {100 * c['t'] / Db:.2f}% draws {len(s)} {[round(x, 1) for x in s]}"
              f" F1 {force(c, s[0]):.0f} kN BHF {[round(x) for x in bhf_range(c, s[0], Rd)]} kN")
