# LiftOff | Business Strategy & Performance Optimization

[Engineering portfolio](https://github.com/Ighorreis97) · KTH Royal Institute of Technology · ME1003 Industrial Management · Autumn 2026

**Individual business simulation · Strategic decision-making · Financial performance · Competitive analysis**

I managed LiftOff in the Hubro Business Simulation, a competitive virtual market in which each participant operated a company over 12 business quarters. The objective was to maximize final equity rather than simply maximize sales or production.

![LiftOff performance dashboard](images/performance-dashboard.svg)

## Executive summary

| Indicator | Result |
| --- | ---: |
| Initial simulated equity | $200,000 |
| Final simulated equity | **$6,491,893** |
| Equity multiplier | **32.46×** |
| Increase in equity | **3,145.95%** |
| Final course ranking (self-reported) | **4th in a 423-student cohort (top 1% of cohort)** |
| Simulation horizon | 12 quarters |
| Individual market position | **1st in all four displayed metrics** |

The course instructions identify total equity as the sole winning metric. The photographed leaderboard showed LiftOff in third place while the rankings were still updating; the final fourth-place result and course enrollment of 423 are self-reported. The number of completed submissions is not independently established.

## Results: value creation versus volume

![Final reported leaderboard positions](images/final-rank-percentages.svg)

| Metric | LiftOff result | Rank in five-company market | Final overall rank (reported) | Top share of cohort |
| --- | ---: | ---: | ---: | ---: |
| Total equity | $6,491,893 | 1 | **4 / 423** | **Top 0.95%** |
| Net income | $972,451 | 1 | **12 / 423** | **Top 2.84%** |
| Revenue from sales | $2,743,400 | 1 | 98 / 423 | Top 23.17% |
| Units produced | 9,838 | 1 | 97 / 423 | Top 22.93% |

The market consisted of LiftOff and four computer-controlled competitors. The overall leaderboard compares companies across the simulation; it is distinct from the five-company market ranking. The final overall positions (4, 12, 98 and 97) were reported by the participant after the photographs, which recorded interim positions of 3, 9, 81 and 82 respectively. Percentages use final rank divided by the reported course enrollment of 423, not a separately verified count of completed simulations.

## Business interpretation

The standout result is the contrast between equity and sales or production rank. LiftOff achieved a much stronger relative position in the objective that mattered most than in volume-based measures. This illustrates why selecting the right performance indicator is important: output volume and financial value are not interchangeable.

The final equity was 16.23× the course's $400,000 pass threshold. In its individual market, LiftOff achieved approximately 3.37× the equity of the next-ranked company ($1,924,703).

These figures describe outcomes, not a causal explanation of the decisions that produced them. Detailed quarterly financial statements and decision logs are not available in the evidence supplied, so this case study does not invent a pricing, financing, investment or production strategy.

## What this project demonstrates

- Working toward an explicit business objective over multiple decision cycles.
- Comparing results using financial and operational indicators rather than a single volume measure.
- Competitive performance and an interest in evaluating trade-offs.
- Applying the same performance-oriented mindset used in my engineering projects to a business environment.

## Evidence and reproducibility

- [Performance data (CSV)](data/results.csv)
- [Calculations, interpretation and evidence notes](docs/analysis.md)
- [Reproduce the calculated metrics](analysis.py)

Charts are reconstructed from the supplied score photographs, course instructions and participant-reported final rankings. They are not a quarterly time series or newly executed simulation. All dollar values represent simulated results, not actual revenue, investment returns or a real company.

## Academic context

Ighor Halmenschlager Reis — KTH Royal Institute of Technology, ME1003 Industrial Management, 2026. Individual Hubro Business Simulation.
