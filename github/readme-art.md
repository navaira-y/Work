# Dana Habayeb — art that tells a story

A scroll-driven gallery site for the acrylic artist Dana Habayeb: fifteen originals and six prints, shown in a hero collage, a 3D path of travelling cards and a circular gallery.

**Live:** https://navaira-y.github.io/art/

## Where the code is

GitHub Pages builds this site from the `arena/01a05962-art` branch, not from `main`:

- **`main`** (this branch) — the source media: the `image-*.png` and `*.webp` masters of the artworks, and the reference and section videos.
- **`arena/01a05962-art`** — the site itself (`site/index.html`, `site/css/style.css`, `site/js/`), the asset tools in `tools/`, and a README that walks through the page section by section.

The page is static HTML, CSS and JavaScript with no framework. `tools/build_assets.sh` converts the masters to WebP and regenerates the asset manifest the loader reads.
