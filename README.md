# Cartoon VFX Maker

English manual and public support resources for **Cartoon VFX Maker**, a cartoon effect authoring tool for Unity by FlyCat.

- Documentation: https://hyunter777.github.io/cartoon-vfx-maker-doc/
- Quick start: https://hyunter777.github.io/cartoon-vfx-maker-doc/quick-start/
- Effect list: https://hyunter777.github.io/cartoon-vfx-maker-doc/effects/
- Q&A: https://github.com/hyunter777/cartoon-vfx-maker-doc/discussions/categories/q-a
- Bug reports: https://github.com/hyunter777/cartoon-vfx-maker-doc/issues
- Publisher website: https://www.flycat.co.kr

This repository holds documentation, support templates and the build scripts. The Unity project, the product implementation, the font files and the paid assets are not part of it. Building the manual needs Python only, not Unity.

## Build and preview

Use Python 3.12 and a local virtual environment. Run these commands from the directory that holds this README and `mkdocs.yml`:

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe scripts/build.py
.venv/Scripts/python.exe -m mkdocs serve
```

On Linux and macOS use `.venv/bin/python`. `scripts/build.py` runs `mkdocs build --strict` and then checks the file list, the local links and the public wording rules. The output goes to `site/`, which is ignored, together with `.venv/` and the Python caches. No global package is changed. `--output` writes the site to a directory outside the documentation source.

## Page sources

| File | Page |
|---|---|
| `docs/en/index.md` | Welcome, package contents, page guide |
| `docs/en/quick-start.md` | Open, pick, tune, export, place |
| `docs/en/dependencies.md` | Unity and pipeline versions, packages, folders |
| `docs/en/editor.md` | Library, preview, timeline, properties, shortcuts |
| `docs/en/export.md` | Export settings and written files |
| `docs/en/runtime.md` | Prefab layout and the two runtime components |
| `docs/en/effects.md` | Every effect, look and combo |
| `docs/en/faq.md` | Common problems |
| `docs/en/changelog.md` | Release notes |
| `docs/en/support-license.md` | Support and third-party notices |

Screenshots are not part of this repository yet. Each page marks the places where a picture belongs with an HTML comment such as `<!-- screenshot: the editor window -->`, so a later pass can add them.

## Support

See [SUPPORT.md](SUPPORT.md). Use Q&A for usage questions and Issues for reproducible bugs. Do not post the package, private information or a complete project.

## Publication

The manual (Vol. 1 and Vol. 2) is published at https://hyunter777.github.io/cartoon-vfx-maker-doc/ from the `gh-pages` branch, built from `main` with MkDocs 1.6.1. Deploy an update with `.venv/Scripts/python.exe -m mkdocs gh-deploy --force --strict` after checking the build with `scripts/build.py`.

`deployment/pages-workflow.yml` stays an inactive template, kept outside `.github/workflows` on purpose. Pages is configured by hand to build the `gh-pages` branch root. `deployment/welcome.md` is a prepared announcement.

Copyright © 2026 FlyCat. See [LICENSE](LICENSE) and [support and licenses](docs/en/support-license.md). The site uses system fonts (`font: false`) and ships no font files.
