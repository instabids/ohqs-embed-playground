# OHQS Embed & shadcn/ui Snippet Playground

Zero-dependency, cookie-free interactive embed generator and **shadcn/ui** CLI snippet studio for all **301 live U.S. home-project embeds (`225` sizing calculators + `76` reference widgets)** and **11 installable `shadcn/ui` registry items** maintained by **InstaBids Labs, Inc.** ([instabids.ai](https://instabids.ai)).

- **Live Interactive Studio (GitHub Pages):** [instabids.github.io/ohqs-embed-playground](https://instabids.github.io/ohqs-embed-playground/)
- **Live Calculator Directory:** [`instabids.ai/us/calculators`](https://instabids.ai/us/calculators) (`225` live calculators + `76` live reference widgets = `301` live embeds)
- **Live shadcn/ui Registry:** [`instabids.ai/us/r/registry.json`](https://instabids.ai/us/r/registry.json) (`11` CLI-installable items)

## Supported 1-Click Copy Targets

1. **HTML (`w.js`) & Sandboxed `<iframe>`** — single script tag (`data-credit="off"` default)
2. **shadcn/ui CLI** — `npx shadcn@latest add https://instabids.ai/us/r/<item>.json`
3. **React 18/19 (`@instabids/ohqs-react`)** — `<InstabidsCalculatorEmbed slug="..." credit="off" />`
4. **Vue 3 (`@instabids/ohqs-vue`)** — `<InstabidsCalculatorEmbed slug="..." credit="off" />`
5. **Svelte 5 (`@instabids/ohqs-svelte`)** — `<InstabidsCalculatorEmbed slug="..." credit="off" />`
6. **Web Components (`<instabids-calc-embed>`)** — Squarespace, Wix, Webflow, Shopify, or plain HTML

## Product & Privacy Boundaries

- **Pure physical quantities & reference lookups only:** Every calculator and reference widget computes dimensions, volumes, loads, airflow, material counts, and dated public-record lookups — never invented dollar prices or cost estimates.
- **Neutral attribution off by default:** Every generated snippet defaults to `credit="off"` / `data-credit="off"`. Optional credit captions use `rel="nofollow noopener noreferrer"`.
- **Zero cookies, zero API keys, zero telemetry, zero `innerHTML`.**

## Validation

```bash
python3 tests/validate_playground.py
```

## License

MIT License — see [LICENSE](LICENSE).
