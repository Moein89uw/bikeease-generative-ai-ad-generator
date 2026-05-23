# BikeEase Advertisement Generation Report

## Best setup in this run

- Model/engine: `deterministic_demo` via `demo`
- Prompt type: `tuned`
- Average overall score: `1.0000`

## Prompt comparison summary

| engine   | model              | prompt_type   |   relevance |   promotion |   cta |   tone |   structure |   penalty |   overall |
|:---------|:-------------------|:--------------|------------:|------------:|------:|-------:|------------:|----------:|----------:|
| demo     | deterministic_demo | tuned         |    1        |           1 |     1 |      1 |         1   |         0 |      1    |
| demo     | deterministic_demo | baseline      |    0.916667 |           1 |     1 |      1 |         0.1 |         0 |      0.84 |

## Representative generated ads

### deterministic_demo / baseline / CityCruze 7

- Overall score: `0.865`
- Quality flags: `none`

Ride smarter with BikeEase and the CityCruze 7. This urban commuter e-bike is built for daily commuters and students with long battery range, lightweight frame, integrated lights, smooth pedal assist. Enjoy 15% off weekend rentals and Book your ride today.

### deterministic_demo / tuned / CityCruze 7

- Overall score: `1.0`
- Quality flags: `none`

Headline: Make Every Ride Easier with the CityCruze 7
Body: Designed for daily commuters and students, this urban commuter e-bike brings long battery range, lightweight frame, integrated lights, smooth pedal assist into a eco-friendly city mobility experience. For a limited time, BikeEase is offering 15% off weekend rentals, so riders can move through the city with more comfort, flexibility, and confidence.
CTA: Book your ride today.

## Interpretation

The default deterministic engine is included for reproducibility. It is not a true LLM, but it lets the repository run in automated tests and demonstrates the input/output structure. For real local LLM generation, install the optional dependencies and run the scripts with `--engine huggingface`.

The heuristic score should not be treated as a substitute for human marketing review. It is a lightweight way to compare whether outputs mention the right campaign details, include the promotion, include a call to action, and avoid obvious prompt leakage.
