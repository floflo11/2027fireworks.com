# 2027fireworks.com

Miniature cities, one shared sky each, and a countdown to midnight on New Year's Eve. Everyone looking at a city sees the same fireworks at the same moment, and anyone can launch their own.

**Watch it live: [2027fireworks.com](https://2027fireworks.com)**

![Tokyo at night in miniature](previews/tokyo_wide.jpg)

## Add your city or your firework

Your city isn't here yet? Build it, and the page will say **City by @you**.

- **A firework** takes about five minutes and no code: [draw it](https://2027fireworks.com/?design) and paste it into [this form](../../issues/new?template=firework.yml).
- **A city** is one Blender script and three short lines of data: [the guide](CONTRIBUTING.md#add-a-city).
- **No time to build?** [Ask for a city](../../issues/new?template=city.yml) and someone else may pick it up.

## Run it on your computer

You need Node 22 or later. Blender is only needed to build cities.

```bash
npm install
npm run dev
```

Open http://localhost:8787/sydney. To rehearse midnight 20 seconds from now, on your screen only: http://localhost:8787/sydney?midnight=20

## How it works

| Part | Where |
|---|---|
| City models, built and lit by Python scripts in Blender | `blender/` |
| The page: three.js scene, fireworks, sound | `src/` |
| Shared skies, chat, reminders: a Cloudflare Worker with Durable Objects | `server/` |
| Fireworks drawn by the community | `community/fireworks/` |

- A sky holds 80 people. When it fills up, the next person starts a new one.
- A firework travels as a tiny recipe (shape, colours, place, seed), so every screen draws the same burst at the same time.
- Each city has one host animal. It is a bot, it is always labelled "bot", and it is never counted as a person.
- Chat goes through a word filter that also blocks links and contact details. Three reports hide someone.
- Reminders store only the browser's push address, and delete it once it has rung.

## Tests

`npm test` runs the unit tests. With the site running, `node tests/live.mjs` checks a real shared sky. On a slow computer: `SLOW=5 node tests/live.mjs`.

## Host your own copy

Change `routes` in `wrangler.jsonc` to your own domain, or remove it, then run `npx wrangler login` and `npm run deploy`. For notifications, add a secret called `VAPID_KEY` holding a P-256 private key as JSON (JWK).

## Licence

[MIT](LICENSE). Contributions are accepted under the same licence.
