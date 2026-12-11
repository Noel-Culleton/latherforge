# Website preview

Local preview only. Nothing here deploys anything.

```bash
python3 build.py                      # regenerates dist/ and prints the SEO audit
python3 -m http.server -d dist 8080   # preview at http://localhost:8080
```

Edit `CONFIG` at the top of `build.py` for text, services, towns, guides and prices. Design is in `src/site.css` and `src/site.js`.
The street scene is drawn in `scene.py`. Video prompts: `VIDEO-PROMPTS.md`. SEO: `SEO.md`.
