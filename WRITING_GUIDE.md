# Writing Samyak Jha’s notes

## One idea per article

Aim to leave the reader able to do one mathematical thing: compute a reduced
state, prove an identity, explain a hypothesis, or recognize a counterexample.
A short, complete argument is enough for a daily note. A larger proof can become
several linked articles.

The included posts are examples. Check their mathematics and revise the wording
before publishing them under your name.

## Choose a collection

The site has three Jekyll collections:

| Subject | Topic argument | Folder |
| --- | --- | --- |
| QIT notes | `qit` | `_qit/` |
| Sum of squares notes | `sos` | `_sos/` |
| Differential privacy | `privacy` | `_privacy/` |

Create an unpublished note with a command such as:

```sh
python3 scripts/new-note.py --topic sos "Why a Gram matrix gives a sum of squares"
```

Use `--topic qit` or `--topic privacy` for the other collections. The default is
`qit`. The script makes a filename from the title and refuses to overwrite another
note. Alternatively, copy `templates/daily-note.md` into the chosen folder and
replace its title and date placeholders. The filename does not need a date prefix.

For example, `_sos/why-a-gram-matrix-gives-a-sum-of-squares.md` may begin:

```yaml
---
layout: note
title: "Why a Gram matrix gives a sum of squares"
date: 2026-12-10
published: false
math: true
---
```

Preview unpublished notes with:

```sh
bundle exec jekyll serve --livereload --unpublished
```

Write in your editor, save, and inspect the updated page. When the note is ready,
set `published: true` or remove that key, then commit it. Keep the file in the same
folder: the example above will use `/sos/why-a-gram-matrix-gives-a-sum-of-squares/`.
Normal website builds exclude notes marked `published: false`.

The template includes optional metadata. For a note without equations, set
`math: false` so it does not load KaTeX.

## Article structure

Use this outline when helpful, and remove unnecessary headings:

1. **The question:** what will the note resolve?
2. **A small example:** give the reader a concrete calculation.
3. **The statement:** include the hypotheses and the norm convention.
4. **The argument:** explain the step that is easy to miss.
5. **Why it matters:** identify another calculation or theorem it enables.
6. **Try it:** ask one question that changes the example.
7. **Sources:** give the author, title, link, and relevant section or theorem.

Keep the main argument visible in ordinary prose. An expandable section can hold
an exercise solution. A diagram is useful when it explains something more clearly
than the text; an article does not need one to be complete.

## Mathematics

Use `$$...$$` for inline mathematics and `$$` on separate lines for a display:

```markdown
The reduced state is $$\rho_A=\operatorname{Tr}_B(\rho_{AB})$$.

$$
\lvert\Omega_d\rangle
=\frac1{\sqrt d}\sum_{i=1}^d\lvert ii\rangle.
$$
```

Put blank lines around a displayed equation. In inline mathematics, use `\lvert`
and `\rvert` for ket and bra bars, `\mid` for a conditional bar, and `\lVert` and
`\rVert` for norms. An unescaped `|` can trigger Markdown table parsing.

Kramdown preserves these expressions and KaTeX renders them on mathematical
pages. The article's navigation and ordinary text do not need JavaScript.

The current website does not implement arbitrary LaTeX packages or a complete
bibliography toolchain. Full `.tex` documents, custom package files, automatic
cross-references, and BibTeX/BibLaTeX need a separate workflow validated with your
actual sources. For now, cite sources with ordinary links and section numbers.

## A daily session

If you already understand the mathematics, try a 60–90-minute session: choose one
question, check the calculation separately, draft the explanation, verify the
proof, and inspect the rendered page. Learning a new proof may take much longer;
the time range is only a planning suggestion.

Keep a backlog of small questions and rotate among worked examples, proof notes,
counterexamples, and explanations of one lemma from a paper. Roughly 400–900 words
can be a useful scope for an ordinary note, but use the length the argument needs.

If a claim remains uncertain, leave it as a draft or identify the unresolved step.
A question you have not answered is not automatically an open research problem.
Cite the sources you used and record a correction when a published claim changes.

## Some starting questions

Choose a question from the subject you are working on that day:

1. **QIT:** How can a pure state have a mixed marginal? Compute a Bell state's partial trace.
2. **QIT:** Where does the transpose trick come from? Track the basis indices and test a complex Pauli matrix.
3. **QIT:** Why are quantum correlations nonsignalling? Sum over one party's outcomes directly.
4. **Sum of squares:** How does a positive semidefinite Gram matrix produce a sum-of-squares polynomial?
5. **Sum of squares:** What does a pseudoexpectation do to a proposed low-degree certificate?
6. **Differential privacy:** Why does post-processing preserve differential privacy?
7. **Differential privacy:** How does an approximation to an exponential-mechanism score affect a utility bound?

For the QIT examples, [Watrous's book](https://cs.uwaterloo.ca/~watrous/TQI/) and
[Palazuelos–Vidick's survey](https://arxiv.org/abs/1512.00419) provide useful starting
references. For every subject, identify the precise source and its assumptions
before extending a statement.

## Before publishing

Check that the central claim has all its assumptions, the proof can be reproduced,
and the sources are identified. Recheck dimensions, conjugation, transposes, and
norm normalization. Run the actual Jekyll build, inspect the page on a narrow
screen, and try its links and exercise disclosures using the keyboard.
