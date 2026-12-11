---
name: irish-sme-site-builder
description: Build, change or test the AppMasterLabs static site (formerly AI Ready Ireland) for Irish small businesses and constituency offices (python build.py, CONFIG, SVG main-street scroll story, SEO audit, 3-step form, Lighthouse). Use for any redesign, new service/town/guide page, SEO fix, or preview test of that site. Preview only; never deploys.
---

# Irish SME site builder (preview only)

Location: `ai-ready-ireland/`. Never deploy, change DNS or touch LetsHost unless Noel explicitly says so.

## Layout
- `build.py`: CONFIG at the top (brand, services, towns, guides, projects, story, TD copy, `site_url`, `price`, `form_action`), page builders, SEO audit. Run `python3 build.py`; it writes `dist/` and prints "SEO audit: N pages checked, 0 with problems". Fix anything it reports.
- `scene.py`: the main street at dusk as SVG. Shops are `.shop` groups; CSS fades the `.warm` layers in when JS adds `.lit`.
- `src/site.css`, `src/site.js`: all design and behaviour. Story: sticky stage, `data-step`, shops light as scroll progresses; on narrow screens the `.world` group slides to the active shop (centres in `cx` in site.js must match shop x + 170).
- `src/img/` posters (`hero-wide.webp`, `hero-tall.webp`, `og.jpg`) are rendered by `tools/render.cjs` from `tools/scene.svg`. If shop positions change, regenerate: `python3 -c "from scene import scene; open('tools/scene.svg','w').write(scene('p', rain=False))"` then `NODE_PATH=$(npm root -g) node tools/render.cjs` and convert with Pillow.
- Video: put files in `src/video/main-street-16x9.mp4` / `-9x16.mp4`; the build wires them automatically. Prompts are in `VIDEO-PROMPTS.md`.

## Rules learned
1. Do not invent content: no testimonials, client logos, prices or statistics. A service with `price=None` shows no price. Proof is Noel's own projects only.
2. `site_url` empty means every page is `noindex` and robots.txt disallows all. Set it only for a real live address. Lighthouse SEO is about 63 in preview and 100 when indexable; that gap is expected.
3. Each page needs: title 60 characters or fewer, description 110 to 160, one H1, primary keyword in title and the first 160 words, canonical, OG, JSON-LD. The audit enforces this; set `kw` per page.
4. Body text 19 to 20px, buttons at least 56px tall, serif headings, navy `#0A1A3A`, lamp gold `#E2B53F`, paper `#F6F7F9`. Gold text on white fails contrast, use `--gold-ink`.
5. Forms run in preview mode when `form_action` is empty ("nothing was sent"). Do not wire a real endpoint without being asked.
6. Town pages share a template: thin duplicate content risk. Add real local detail or cut them.

## Verify before saying it is done
```bash
python3 build.py && (python3 -m http.server -d dist 8080 &)
NODE_PATH=$(npm root -g) node tools/test.cjs        # form steps, overflow at 390/1440, console errors
NODE_PATH=$(npm root -g) node tools/final-shots.cjs # screenshots into screenshots/
# Lighthouse (install once in a scratch dir: npm i lighthouse@12)
CHROME_PATH=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome npx lighthouse http://localhost:8080/ --chrome-flags="--headless --no-sandbox" --only-categories=performance,seo,accessibility,best-practices
```
Targets: performance 85+ on service pages, 70+ on the home page (measured 99 to 100). Stop any server you started.
