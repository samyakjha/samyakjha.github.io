# Samyak Jha’s notes

A small Jekyll website with note collections for **QIT**, **Sum of squares**, and **Differential privacy**, plus a **Papers** section. It uses a white background,
system text fonts, blue underlined links, and a single column for each article.
Navigation uses ordinary links and does not require JavaScript. KaTeX is loaded
only for pages marked `math: true`.

The two sample posts are editable examples. Update the author details and example
dates before publishing them.

## Set up your existing GitHub site

This starter is prepared for:

- Repository: [samyakjha/samyakjha.github.io](https://github.com/samyakjha/samyakjha.github.io)
- Website: [https://samyakjha.github.io](https://samyakjha.github.io)
- Publishing branch: `main`, using the repository root.

The changes are prepared locally until you upload them. You do not need to install
Ruby on your computer to publish through GitHub Pages: GitHub will build the Jekyll
source after you commit it.

### Upload the files

1. Unzip the supplied upload starter and open the inner **`notes-site`** folder.
   It contains `_config.yml`, `index.html`, `_qit`, `_sos`, `_privacy`, `_layouts`, and `assets`.
2. Open [your repository on the `main` branch](https://github.com/samyakjha/samyakjha.github.io/tree/main).
   At the repository root, choose **Add file → Upload files**.
3. Drag the **contents of `notes-site`** into the upload area. Upload the files and
   subfolders themselves—not the ZIP and not an enclosing `notes-site` folder.
   `_config.yml` and `index.html` must be at the repository root.
4. Commit the upload directly to **`main`**, with a message such as “Set up notes collections”.
   The supplied `Gemfile` and `Gemfile.lock` retain the repository's dependency setup.
5. Open **Settings → Pages**. Under **Build and deployment**, select:
   - **Source:** Deploy from a branch
   - **Branch:** `main`
   - **Folder:** `/(root)`
   Then click **Save**.
6. Wait for the Pages build and deployment to finish. You can check progress in the
   repository's **Actions** tab, then open [your website](https://samyakjha.github.io).

The configuration already uses your site address:

```yaml
url: "https://samyakjha.github.io"
baseurl: ""
```

GitHub's [publishing-source instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
explain these Pages settings.

## Optional: write with a local preview

Install Ruby and Bundler, then run these commands from this folder:

```sh
bundle install
bundle exec jekyll serve --livereload --unpublished
```

Open **http://localhost:4000** and keep the terminal running. Save a post in your
editor to rebuild the page; LiveReload refreshes the browser. This development
feature is separate from the published site's navigation.

After the initial setup, `sh scripts/dev.sh` starts the same session. On Windows,
use the `bundle exec` command directly. See the
[Jekyll installation guide](https://jekyllrb.com/docs/installation/) for setup.

## Write a note in a collection

Each subject is an actual Jekyll collection, with its own source folder and URLs:

| Subject | CLI topic | Source folder | Published URL pattern |
| --- | --- | --- | --- |
| QIT notes | `qit` | `_qit/` | `/qit/your-title/` |
| Sum of squares notes | `sos` | `_sos/` | `/sos/your-title/` |
| Differential privacy | `privacy` | `_privacy/` | `/privacy/your-title/` |

Create a note with Python:

```sh
python3 scripts/new-note.py --topic qit "Why does the partial trace preserve positivity?"
python3 scripts/new-note.py --topic sos "A quadratic form as a sum of squares"
python3 scripts/new-note.py --topic privacy "Why post-processing preserves privacy"
```

The default topic is `qit`, so the command also works without `--topic`. An optional
`--date YYYY-MM-DD` sets the date metadata. The script creates a slug filename in
the selected folder and refuses to overwrite an existing file.

You can also copy `templates/daily-note.md` into the appropriate collection and
replace its title and date placeholders. Collection filenames do not need a date:
for example, `_sos/a-quadratic-form-as-a-sum-of-squares.md`.

New notes have `published: false`. Preview them with:

```sh
bundle exec jekyll serve --livereload --unpublished
```

When a note is ready, set `published: true` or remove the `published` key, then
commit it to `main`. The file stays in its collection; no move or rename is needed.
A normal GitHub Pages build excludes notes marked `published: false`.
`WRITING_GUIDE.md` contains a short article format and suggested questions.

## Mathematics

The starter uses Kramdown to preserve TeX expressions and KaTeX to render them.
Use double dollar delimiters for both inline and display math; placement
selects the form:

```markdown
The density matrix $$\rho$$ has unit trace.

$$
\operatorname{Tr}(\rho)=1.
$$
```

Keep a blank line around displayed equations. In inline equations, use `\lvert`
and `\rvert` for ket and bra bars, `\mid` for a conditional bar, and `\lVert` and
`\rVert` for norms. Raw pipe characters can be interpreted as Markdown tables.

Set `math: true` in a page's front matter when it contains equations. The KaTeX
files and mathematical fonts are included locally; no CDN is required. The body
text uses system fonts. Simple shared macros are configured in `assets/js/math.js`.

This website supports the demonstrated mathematical notation. It does not execute
arbitrary `\usepackage` commands or automatically process `.bib` files. Full
LaTeX documents, automatic theorem/equation references, and BibTeX/Biber workflows
need a separate conversion step tested against your actual source. Normal source
links and Markdown footnotes can be used now.

## What is included

- Three note collections, a Papers collection, and single-column article layouts.
- About and reading-path pages and a 404 page.
- Two sample articles and a reusable daily-note template.
- Local KaTeX assets for mathematical articles.
- Styles for narrow screens, keyboard focus, equations, and printing.

The main proof can stay in ordinary paragraphs. Collapsible boxes use the native HTML disclosure element, so they add no JavaScript:

```markdown
<details class="collapse-box" markdown="1">
<summary>Show the solution</summary>

Write the solution here.

</details>
```

## Change the site

- `_config.yml`: title, description, author, URL, base path, and collection settings.
- `assets/css/main.css`: text size, spacing, and colors.
- `about.md`: a short introduction.
- `reading-path.md`: links between topics.
- `_layouts/note.html`: the article wrapper.
- `_qit/`, `_sos/`, `_privacy/`: the notes in each subject.
- `_papers/`: paper entries; copy `templates/paper.md` to add one.

## Publish later changes

Edit or upload the source files on `main` and commit them. GitHub Pages rebuilds
from the same branch and root folder. Keep the website source at the repository
root; do not replace it with the ZIP or an extra enclosing directory.

For an optional local build check, run:

```sh
bundle exec jekyll build
```

Local output goes into `_site/`. With the branch-based GitHub setup above, upload
the source files rather than `_site`, Bundler folders, or local runtime files.
Check the published result on a wide and a narrow screen, including source links,
long equations, and keyboard navigation.

## References

- [Jekyll layouts](https://jekyllrb.com/docs/layouts/)
- [Jekyll configuration and LiveReload](https://jekyllrb.com/docs/configuration/options/)
- [Kramdown mathematics](https://kramdown.gettalong.org/syntax.html#math-blocks)
- [KaTeX supported commands](https://katex.org/docs/supported)

The source uses standard Liquid/Kramdown features. Third-party licenses are
listed in `THIRD_PARTY.md` and included beside the bundled assets.


## Publishing from VS Code

The repository includes `.github/workflows/pages.yml`, which builds the site with modern Ruby and Jekyll. One time only, open the repository on GitHub, go to **Settings → Pages**, and set **Source** to **GitHub Actions**.

After that, publishing from VS Code is just:

1. Save your files.
2. Open **Source Control** in VS Code.
3. Stage the changes, enter a commit message, and click **Commit**.
4. Click **Sync Changes** (or **Push**).

Every push to `main` triggers the workflow and updates `https://samyakjha.github.io`.
