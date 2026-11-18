# Reproducing data in "Empowering postpartum women: the role of mHealth apps in promoting mental health and obesity prevention" with a random number generator

**Summary**

- All 41 standard errors in the "SE" column of Table 6 equal, in printed order and to all three
  printed decimals, the first 41 draws of `np.random.uniform(0.092, 0.108)` after
  `np.random.seed(0)` (NumPy).
- The paper presents them as the standard errors of its structural equation model's path
  coefficients, added "to enhance transparency" (section "Confidence interval analysis"). It
  does not say that any value was simulated.
- The 95% confidence intervals in the same table follow from those SEs: for 39 of 41 rows, both
  bounds equal the path coefficient printed in Figs. 3–6 minus and plus 1.96 × SE, rounded to
  two decimals.
- Table 6 is new in the published version. The Research Square preprint of the same study,
  posted on 26 May 2025, has Tables 1–5, the same path diagrams, and no standard errors or
  confidence intervals.

## Paper

Huang Xiaocui, Ye Shengyao, Nadia Samsudin, Li Kuan, Lin Xuefen. "Empowering postpartum women:
the role of mHealth apps in promoting mental health and obesity prevention." *BMC Women's
Health* 25, 351 (2025). [doi:10.1186/s12905-025-03907-9](https://doi.org/10.1186/s12905-025-03907-9) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12265318). Received 29 April 2025, accepted
8 July 2025, published 16 July 2025.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table 6

The study is a cross-sectional online survey: "The data were collected via online questionnaire
distributed to a total of 468 Malaysian postpartum women living in Kuala Lumpur, with no missing
data." (Results). The respondents were split by how often they used a fitness app (Daily 100,
Weekly 113, Rarely 151, Never used 104; Table 1), and one structural equation model was fitted
per group. Figs. 3–6 show each group's path diagram with its standardized path coefficients. "In
these diagrams, significant relationships among variables are depicted by solid arrows, while
non-significant relationships are indicated by dashed arrows." (Structural modeling).

Table 6, captioned "Standard errors and confidence intervals", has one row per path for the four
groups (13, 12, 9 and 7 rows; 41 in all), with columns Relationship, Model, SE, and the lower and
upper bound of the 95% confidence interval. The text introducing it (section "Confidence
interval analysis") says: "To enhance transparency and support accurate interpretation of the
SEM results, standard errors (SE) and 95% confidence intervals have been included (Table 6)."

No analysis software is named. Data availability: "The data are not publicly available
due to the Institutional Ethics Committee of UCSI University rules and regulations."

## Finding

The whole SE column is reproduced by:

```python
import numpy as np
np.random.seed(0)
se = np.random.uniform(0.092, 0.108, 41)   # 0.1 +/- 0.008
print(np.round(se, 3))                      # Table 6 "SE", rows 1-41 in printed order
```

- **All 41 cells match** to the three printed decimals, in printed order (Daily rows 1–13,
  Weekly 14–25, Rarely 26–34, Never Use 35–41): stream positions 0–40 of seed 0, with no
  earlier draws.
- **The range is the round one.** On a 0.0005 grid, (0.092, 0.108) is the only range that
  reproduces all 41 values.
- **The confidence intervals are derived from the SEs.** For 39 of 41 rows, the printed bounds
  equal the coefficient from Figs. 3–6 minus and plus round(1.96 × SE, 2). The printed SE and the
  unrounded draw give the same bounds in every row. The two exceptions are under "Not
  explained".
- **No disclosure.** The paper does not say that any value in Table 6 was simulated.

Run `python replay.py` (NumPy only). It writes `compare.csv` and ends with:

```
41 of 41 published SE values reproduced (np.random.seed(0); np.random.uniform(0.092, 0.108, 41), rounded to 3 decimals).
```

### Published vs generated values

Table 6 of the paper. "Published" is the SE as printed; "generated" is the script's output
rounded to three decimals (`compare.csv` has the unrounded values and the difference). All 41
pairs are equal. Rows 12 and 29 are printed "0.1"; their generated values round to 0.100.

<table>
  <thead>
    <tr><th rowspan="2">Row</th><th rowspan="2">Model</th><th rowspan="2">Relationship</th><th colspan="2">SE</th></tr>
    <tr><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td>Daily</td><td>Demographic → Lifestyle</td><td align="right">0.101</td><td align="right">0.101</td></tr>
    <tr><td align="center">2</td><td>Daily</td><td>Demographic → Healthy food</td><td align="right">0.103</td><td align="right">0.103</td></tr>
    <tr><td align="center">3</td><td>Daily</td><td>Demographic → Unhealthy food</td><td align="right">0.102</td><td align="right">0.102</td></tr>
    <tr><td align="center">4</td><td>Daily</td><td>Demographic → Mental health</td><td align="right">0.101</td><td align="right">0.101</td></tr>
    <tr><td align="center">5</td><td>Daily</td><td>Lifestyle → Healthy food</td><td align="right">0.099</td><td align="right">0.099</td></tr>
    <tr><td align="center">6</td><td>Daily</td><td>Lifestyle → Unhealthy food</td><td align="right">0.102</td><td align="right">0.102</td></tr>
    <tr><td align="center">7</td><td>Daily</td><td>Lifestyle → BMI</td><td align="right">0.099</td><td align="right">0.099</td></tr>
    <tr><td align="center">8</td><td>Daily</td><td>Lifestyle → Mental health</td><td align="right">0.106</td><td align="right">0.106</td></tr>
    <tr><td align="center">9</td><td>Daily</td><td>Healthy food → BMI</td><td align="right">0.107</td><td align="right">0.107</td></tr>
    <tr><td align="center">10</td><td>Daily</td><td>Healthy food → Mental health</td><td align="right">0.098</td><td align="right">0.098</td></tr>
    <tr><td align="center">11</td><td>Daily</td><td>Unhealthy food → BMI</td><td align="right">0.105</td><td align="right">0.105</td></tr>
    <tr><td align="center">12</td><td>Daily</td><td>Unhealthy food → Mental health</td><td align="right">0.1</td><td align="right">0.100</td></tr>
    <tr><td align="center">13</td><td>Daily</td><td>BMI → Mental health</td><td align="right">0.101</td><td align="right">0.101</td></tr>
    <tr><td align="center">14</td><td>Weekly</td><td>Demographic → Lifestyle</td><td align="right">0.107</td><td align="right">0.107</td></tr>
    <tr><td align="center">15</td><td>Weekly</td><td>Demographic → Healthy food</td><td align="right">0.093</td><td align="right">0.093</td></tr>
    <tr><td align="center">16</td><td>Weekly</td><td>Demographic → Unhealthy food</td><td align="right">0.093</td><td align="right">0.093</td></tr>
    <tr><td align="center">17</td><td>Weekly</td><td>Demographic → Mental health</td><td align="right">0.092</td><td align="right">0.092</td></tr>
    <tr><td align="center">18</td><td>Weekly</td><td>Lifestyle → Healthy food</td><td align="right">0.105</td><td align="right">0.105</td></tr>
    <tr><td align="center">19</td><td>Weekly</td><td>Lifestyle → BMI</td><td align="right">0.104</td><td align="right">0.104</td></tr>
    <tr><td align="center">20</td><td>Weekly</td><td>Lifestyle → Mental health</td><td align="right">0.106</td><td align="right">0.106</td></tr>
    <tr><td align="center">21</td><td>Weekly</td><td>Healthy food → BMI</td><td align="right">0.108</td><td align="right">0.108</td></tr>
    <tr><td align="center">22</td><td>Weekly</td><td>Healthy food → Mental health</td><td align="right">0.105</td><td align="right">0.105</td></tr>
    <tr><td align="center">23</td><td>Weekly</td><td>Unhealthy food → BMI</td><td align="right">0.099</td><td align="right">0.099</td></tr>
    <tr><td align="center">24</td><td>Weekly</td><td>Unhealthy food → Mental health</td><td align="right">0.104</td><td align="right">0.104</td></tr>
    <tr><td align="center">25</td><td>Weekly</td><td>BMI → Mental health</td><td align="right">0.094</td><td align="right">0.094</td></tr>
    <tr><td align="center">26</td><td>Rarely</td><td>Demographic → Lifestyle</td><td align="right">0.102</td><td align="right">0.102</td></tr>
    <tr><td align="center">27</td><td>Rarely</td><td>Demographic → Healthy food</td><td align="right">0.094</td><td align="right">0.094</td></tr>
    <tr><td align="center">28</td><td>Rarely</td><td>Lifestyle → Unhealthy food</td><td align="right">0.107</td><td align="right">0.107</td></tr>
    <tr><td align="center">29</td><td>Rarely</td><td>Lifestyle → Mental health</td><td align="right">0.1</td><td align="right">0.100</td></tr>
    <tr><td align="center">30</td><td>Rarely</td><td>Healthy food → BMI</td><td align="right">0.099</td><td align="right">0.099</td></tr>
    <tr><td align="center">31</td><td>Rarely</td><td>Healthy food → Mental health</td><td align="right">0.096</td><td align="right">0.096</td></tr>
    <tr><td align="center">32</td><td>Rarely</td><td>Unhealthy food → BMI</td><td align="right">0.104</td><td align="right">0.104</td></tr>
    <tr><td align="center">33</td><td>Rarely</td><td>Unhealthy food → Mental health</td><td align="right">0.099</td><td align="right">0.099</td></tr>
    <tr><td align="center">34</td><td>Rarely</td><td>BMI → Mental health</td><td align="right">0.101</td><td align="right">0.101</td></tr>
    <tr><td align="center">35</td><td>Never Use</td><td>Lifestyle → Unhealthy food</td><td align="right">0.092</td><td align="right">0.092</td></tr>
    <tr><td align="center">36</td><td>Never Use</td><td>Lifestyle → Mental health</td><td align="right">0.102</td><td align="right">0.102</td></tr>
    <tr><td align="center">37</td><td>Never Use</td><td>Healthy food → BMI</td><td align="right">0.102</td><td align="right">0.102</td></tr>
    <tr><td align="center">38</td><td>Never Use</td><td>Healthy food → Mental health</td><td align="right">0.102</td><td align="right">0.102</td></tr>
    <tr><td align="center">39</td><td>Never Use</td><td>Unhealthy food → BMI</td><td align="right">0.107</td><td align="right">0.107</td></tr>
    <tr><td align="center">40</td><td>Never Use</td><td>Unhealthy food → Mental health</td><td align="right">0.103</td><td align="right">0.103</td></tr>
    <tr><td align="center">41</td><td>Never Use</td><td>BMI → Mental health</td><td align="right">0.098</td><td align="right">0.098</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **The SEs do not vary with group size.** Mean SE is 0.1018 in the Daily group
   (n = 100), 0.1008 Weekly (n = 113), 0.1002 Rarely (n = 151) and 0.1009 Never Use (n = 104).
   All 41 lie between 0.092 and 0.108. Standard errors usually shrink roughly with the square
   root of the sample size.
2. **Formatting.** 39 SE cells print three decimals; rows 12 and 29 print "0.1", which is how a
   default number-to-text conversion (Python's `print(round(x, 3))`, a spreadsheet's General
   format) shows 0.100. The 82 confidence bounds all print two decimals and keep trailing zeros
   (0.40, 0.60, −0.40, −0.50).
3. **The bounds are coefficient ± round(1.96 × SE, 2)** in 39 of 41 rows, and the midpoint
   equals the figure's coefficient (within 0.005) in 40 of 41 rows.
4. **Row 20 repeats row 8.** Weekly "Lifestyle → Mental health" has the same SE (0.106) and the
   same interval [0.42, 0.84] as Daily "Lifestyle → Mental health". That interval is centred on
   the Daily coefficient (0.63, Fig. 3), not on the Weekly one (0.67, Fig. 4), which would give
   [0.46, 0.88]. The two SEs are different draws (0.105920 and 0.106268) that both round to
   0.106.
5. **Intervals that include zero for paths drawn as significant.** Table 6 lists exactly the 41
   paths drawn with solid ("significant") arrows in Figs. 3–6. Ten of these 41 intervals include
   0 (rows 3, 9, 11, 16, 19, 26, 27, 28, 30 and 37); in each, |coefficient| / SE is below 1.96.
6. **The preprint has no Table 6.** The Research Square preprint (doi:10.21203/rs.3.rs-6554586/v1,
   "Posted Date: May 26th, 2025") has Tables 1–5 and the same four path diagrams. It contains
   no "Table 6", no "standard error", no "confidence interval" and no "SE". Its text gives the
   same coefficients as the figures (for example "coefficients of 0.63 and 0.67" for lifestyle →
   mental health in the daily and weekly models). The published section introducing Table 6
   says "The manuscript has been carefully revised to clearly reflect this limitation". This
   check runs only when the preprint PDF is in `sources/`.
7. **Table 1 (unrelated to the generator).** The four BMI counts sum to 468, but their printed
   percentages sum to 120.9% (Underweight: 40, printed 10.3%; 40/468 = 8.5%).

## Not explained

- **Row 20's confidence interval** is the Daily row's interval (observation 4), not the Weekly
  coefficient ± 1.96 × SE.
- **Row 30's lower bound** is printed −0.01; coefficient 0.19 − round(1.96 × 0.099, 2) gives
  0.00. The upper bound (0.38) matches. An unrounded coefficient near 0.185 would explain it.
- **The path coefficients.** The figures' coefficients, and the CI midpoints, half-widths and
  bounds, are not reproduced by any indexed generator and seed (`screen/table6_other_columns.screen.json`;
  the SE column was included as a control and is the only hit). Tables 1–5 were screened with the
  article and not flagged.

## Open checks

- Ask the authors for the model output (software log) that gave the standard errors of
  Table 6, and how the confidence intervals were computed.
- Check whether the peer-review history, if published, asked for standard errors.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## Technical notes

- `np.random.seed(0)` seeds NumPy's legacy global `RandomState` (Mersenne Twister MT19937).
  `np.random.uniform(low, high, n)` returns `low + (high - low) * random_sample()`, one 53-bit
  double per value, so the 41 SEs use stream positions 0–40.
  `0.092 + 0.016 * u`; both forms give the same printed values.
- `table6.csv` is transcribed from the article's JATS XML. `figure_path_coefficients.csv` was
  read by eye from the published Figs. 3–6; the preprint's figures show the same numbers.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 6, column 'SE' | `np.random.seed(0)`, then `0.092 + 0.016 * np.random.random_sample(41)` | — | 0–40 | 41 of 41 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table6.csv` | Table 6 as published (41 rows: Relationship, Model, SE, Lower bound, Upper bound) |
| `figure_path_coefficients.csv` | path coefficients and arrow style (solid/dashed) read from Figs. 3–6 |
| `replay.py` | regenerates the SE column with NumPy, compares all 41 cells, writes `compare.csv` |
| `compare.csv` | per row: published SE, exact generated value, difference |
| `checks.py` | generator-free checks: CI bounds vs SE and figure coefficients, formatting, preprint, Table 1 |
| `screen/` | `rngdetect screen` input and output for the other Table 6 columns |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This research received no external funding."
