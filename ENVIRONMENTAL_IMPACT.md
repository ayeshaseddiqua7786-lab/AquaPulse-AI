# Environmental Impact Measurement

The dashboard distinguishes:
- **Measured:** none in the current implementation
- **Estimated:** rule-based sample demand reduction
- **Simulated:** FutureSim conservation effects
- **Projected:** 2031 planning comparisons

FutureSim conservation savings are calculated as:

`projected demand after conservation = projected demand × (1 - conservation / 100)`

The supply-demand gap is:

`gap = demand after conservation - available supply`

These outputs are not physical water savings or verified benefits.
