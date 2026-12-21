# Portfolio site

Personal portfolio of quant, machine learning and quantum research projects, built with
[Astro](https://astro.build) and deployed to GitHub Pages.

## Run locally

```bash
npm install
npm run dev        # http://localhost:4321
npm run build      # static site in dist/
```

## Add a project

Create one file in `src/content/projects/`, e.g. `momentum-backtest.mdx`:

```mdx
---
title: 'Cross-sectional momentum with transaction costs'
summary: 'One sentence a recruiter reads on the card.'
category: quant            # quant | ml | research
status: complete           # complete | in-progress | planned
period: 'Jan 2027'
tags: ['Backtesting', 'pandas']
code: 'https://github.com/LjubaCeranic/momentum-backtest'
metrics:
  - { label: 'out-of-sample Sharpe, net of costs', value: '0.00' }
featured: true
order: 1
---

## Question
## Data
## Method   (LaTeX works: $\mu$ and $$...$$)
## Results
## Limitations and what I'd do next
```

The page, the card on the Projects page and (if `featured: true`) the card on the home page
appear automatically.

## Charts

Charts are SVGs generated from the CSV files in `data/`, with numbers taken from the project
reports. Regenerate them with `npm run figures` (needs Python with matplotlib).

## Deploy

Pushing to `main` runs `.github/workflows/deploy.yml`. In the repository settings, set
**Pages → Source** to **GitHub Actions**. For a repository named `<user>.github.io` no further
config is needed; for any other name set `BASE_PATH=/<repo-name>` (see `astro.config.mjs`).
