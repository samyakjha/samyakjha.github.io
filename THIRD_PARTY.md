# Third-party assets

The website uses system fonts for article text and ordinary HTML links for
navigation. It loads KaTeX only on pages marked `math: true`.

## KaTeX

- Version: **0.19.1**.
- Project: https://katex.org/
- Source: the official `katex` npm package.
- License: MIT; included at `assets/vendor/katex/LICENSE`.
- The distribution includes the mathematical font files used by KaTeX.

Keep the bundled license and any asset-specific notices when redistributing these
files. All required KaTeX assets are local; the site does not fetch them from a CDN.
