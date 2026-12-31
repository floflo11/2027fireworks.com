# Add something to the sky

Thanks for joining in! We'll credit you on the site for anything we add. If you get stuck, open a pull request anyway and say where, and we'll sort it out together. Please only send your own work. It will be shared under the [MIT licence](LICENSE).

## Add a firework

Without code:

1. Open [2027fireworks.com/?design](https://2027fireworks.com/?design), choose two colours and draw on the round pad.
2. Launch it to see it in the sky. When you like it, press **Copy design**.
3. Paste it into the [firework form](../../issues/new?template=firework.yml).

With a pull request: save it as `community/fireworks/<name>.json`, then run `npm run build` and `npm test`.

```json
{"name": "Star", "by": "@you", "colors": [2, 1], "strokes": [[0, 88, 22, 31, 84, 27]]}
```

`strokes` is a list of lines, each written x, y, x, y and so on, from -100 to 100 with up as positive. Use at most 12 lines and 96 points. `colors` are positions 0 to 7 in the row of colours on the site.

Accepted designs are used for the firework that greets each new arrival.

## Add a city

You need [Blender](https://www.blender.org/download/) 5 or later and Node 22 or later. First check the [open pull requests](../../pulls) and issues, so two people don't build the same place.

**1. Copy the template**

```bash
cp blender/template.py blender/lisbon.py
```

Use a short id in lowercase letters only. Everything is in metres at real size, Z is up, and the tray is always 520 units in radius, whatever its size in metres.

**2. Build and look**

```bash
cd blender && ./all.sh lisbon preview
```

This writes `previews/lisbon_wide.jpg` and `lisbon_close.jpg`. On Windows or Linux, set `BLENDER` to where Blender is installed. Compare your picture with the other cities:

- Two to four landmarks that people recognise at once, at the right height next to each other.
- Lit from within: glowing windows, warm floodlights on the landmarks, dark sky.
- Water at the front if the city has any. It doubles every light.
- Nothing above the skyline in the middle. That space is for the fireworks.

**3. Bake and pack**

```bash
cd blender && ./all.sh lisbon bake
```

```bash
node tools/pack.mjs lisbon
```

You get `public/cities/lisbon.glb` and `lisbon.webp`. Please keep the `.glb` under 2 MB, so phones can load it.

**4. Add its data**

- `src/cities.ts`: one row, placed in order of midnight, with `by:'your-github-name'`.
- `src/map.ts`: latitude, longitude and the side its label sits on.
- `src/cute.ts`: eight animals known in your country, 10 letters or fewer each. The first one becomes the city's host.

**5. Check and send**

```bash
npm test && npm run dev
```

Open http://localhost:8787/lisbon and `?midnight=20`, on a phone-sized window too. Then open a pull request with both preview pictures.

## What happens next

An automatic review by Claude reads your pull request, usually within a couple of hours, and either approves it or says exactly what to change. It can make mistakes, so just reply if something looks wrong. Approved drawings and cities then go live by themselves, a little later if a midnight is close. Iris looks at code changes in person. For that to work, put your own GitHub name in `by` and keep other changes in a separate pull request.

## What we can't accept

- Models, textures or scans taken from somewhere else, unless their licence allows it and you name the source.
- Logos, flags used as slogans, political or religious messages, or anything that mocks a place.
- Code that contacts other services or tracks visitors.

## Changing the site itself

Small fixes are welcome as pull requests. For anything bigger, open an issue first.

Found a security problem? Please use **Report a vulnerability** under the Security tab, not a public issue.
