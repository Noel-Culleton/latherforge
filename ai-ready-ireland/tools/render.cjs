// Renders hero posters from the SVG scene, and (with --shots) before/after screenshots.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..');
(async () => {
  const svgPath = path.join(root, 'tools', 'scene.svg');
  const svg = fs.readFileSync(svgPath, 'utf8');
  const b = await chromium.launch();
  const shot = async (w, h, vb, out) => {
    const pg = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const s = svg.replace('viewBox="0 0 1600 900"', `viewBox="${vb}"`).replace('class="street"', 'class="street" style="width:100%;height:100%;display:block"');
    await pg.setContent(`<style>body{margin:0;overflow:hidden}.fascia{font:600 30px Georgia,serif;fill:#F3EAD0}.warm,.sign-lit,.glow{opacity:0}</style><div style="width:${w}px;height:${h}px">${s}</div>`);
    await pg.screenshot({ path: out });
    await pg.close();
  };
  await shot(1600, 900, '0 -110 1600 900', '/tmp/hero-wide.png');
  await shot(720, 1280, '180 -1050 1240 2205', '/tmp/hero-tall.png');
  await b.close();
})();
