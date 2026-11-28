# Danish Ferry Seasonality Lab

A Statistics Denmark analysis of monthly domestic ferry passengers and private cars from 2019 to 2025. Compare a route with 2019, browse the route rankings, inspect missing months and export the monthly comparison.

[Open the live explorer](https://ehsan-ch.github.io/danish-ferry-seasonality-lab/)

In 2025, domestic ferries recorded **11.312 million passenger trips**, of which **37.2%** were in June–August. Private cars had a **32.3%** summer share. July was the peak passenger month in every year in the study. The passenger summer share reached **46.3%** in 2020, even as annual trips fell from **11.042 million** in 2019 to **10.286 million** in 2020. These are descriptive counts of trips, not unique passengers.

## Reproduce

Run `python build.py` and `python -m unittest -v` in Python 3.12 and open `index.html` directly. There are no external dependencies.

## Method

- Retain 84 monthly observations for each route and metric where available. Aggregate and individual route records coexist. The national panel uses the separately published total route code and does not sum the named routes.
- Annual metrics require all twelve months. Retain source zeros as observed, including zeros for historic route codes. A route with a complete zero total has no summer share or peak. Compare percentages to a complete positive 2019 baseline.
- Passenger values arrive in thousands and are multiplied by 1,000 for display and export. The displayed precision is limited by the published data. Car values are counts. Summer means June–August inclusive.
- The source can revise monthly data, and routes and schedules can change. The ranking is by reporting code. Completeness over historic route codes does not measure service availability.

## Source

[Statistics Denmark, SKIB33](https://m.statbank.dk/TableInfo/SKIB33?lang=1). The English metadata and frozen JSON-stat payload are bundled under `data/`. Download query: `https://api.statbank.dk/v1/data/SKIB33/JSONSTAT`, `lang=en`, all ferry route codes, ENHED 8005 and 8020, and explicit months `2019M01` through `2025M12`. The payload revision is 24 November 2026 at 07:00 UTC. Source data are attributed to Statistics Denmark under its [CC BY 4.0 open data terms](https://www.dst.dk/en/Statistik/hjaelp-til-statistikbanken/api). MIT applies to the project code.
