# Complex Analysis

A course in complex analysis, at the level of the last undergraduate year
or the first graduate year, written to be read alongside two textbooks:

- **Sasane & Sasane**, *A Friendly Approach to Complex Analysis* (2nd
  edition, 2024) — a gentle introduction from complex numbers to residues
  and harmonic functions, with complete solutions to its exercises;
- **Stewart & Tall**, *Complex Analysis* (2nd edition, 2018) — the theory
  built from geometric and topological intuition, up to homotopy and
  homology versions of Cauchy's theorem, conformal maps, analytic
  continuation and Riemann surfaces.

Stein & Shakarchi, *Complex Analysis* (Princeton Lectures in Analysis II),
is the reference for the advanced chapters; Needham, *Visual Complex
Analysis*, for geometric pictures; and Eiderman, *An Introduction to
Complex Analysis and the Laplace Transform*, for conformal mappings in
applications and for the Laplace transform.

The repository holds the same three kinds of documents as the other books
of the series.

- **The book** (`book/`) explains each topic once. Each chapter ends with a
  box giving the matching sections of the textbooks, and with exercises;
  the solutions are in a separate volume.
- **The reading guides** (`guides/`), one to Sasane & Sasane and one to
  Stewart & Tall. A guide does not explain the theory again. For each
  chapter of its textbook it says where the material is in the book, what
  the authors do differently and what to watch for, and it deals with the
  textbook's exercises. Sasane & Sasane solve all their exercises, so that
  guide points to their solutions; Stewart & Tall give few solutions, so
  that guide solves their exercises in full.
- **The Essentials** (`book/essentials.tex`), a revision volume: for each
  chapter of the book, the definitions, statements, methods, proofs worth
  knowing, classic examples, pitfalls and typical exercises, ranked by
  stars (0 to 3), without the full proofs. Every box can be read on its
  own; its corner gives the number and page of the result in the book.

**Prerequisites.** The book builds on others of the series and cites
their results instead of proving them again:

- [*Topology*](https://github.com/CL-BZH/topology): metric spaces,
  completeness, compactness, connectedness, uniform convergence and
  Arzelà–Ascoli;
- [*Measure theory*](https://github.com/CL-BZH/measure-theory): the
  Lebesgue integral (in the last chapter);
- [*Functional analysis*](https://github.com/CL-BZH/functional-analysis),
  for a few remarks.

**Status: drafted.** All chapters of the book, the solutions and both
reading guides are written; none is yet reviewed. The status column below
says, for each chapter, whether it is *planned*, *drafted* (written, not
yet checked) or *reviewed* (checked by the author). The guides are listed
in [`guides/README.md`](guides/README.md).

The PDFs are rebuilt by GitHub Actions on every push to `main`:

- [the book](https://github.com/CL-BZH/complex-analysis/releases/download/latest/Complex_Analysis.pdf)
- [solutions to the exercises](https://github.com/CL-BZH/complex-analysis/releases/download/latest/Complex_Analysis_Solutions.pdf)
- [the Essentials](https://github.com/CL-BZH/complex-analysis/releases/download/latest/Complex_Analysis_Essentials.pdf) (revision volume)
- [reading guide to Sasane & Sasane](https://github.com/CL-BZH/complex-analysis/releases/download/latest/Guide_Sasane_Sasane.pdf)
- [reading guide to Stewart & Tall](https://github.com/CL-BZH/complex-analysis/releases/download/latest/Guide_Stewart_Tall.pdf)

## Contents and concordance

Sections of Sasane & Sasane, sections of Stewart & Tall, chapters and
sections of Stein & Shakarchi, and chapters of Needham and of Eiderman.
A dash means that the textbook does not treat the topic.

| | Chapter | Status | Sasane & Sasane | Stewart & Tall | Stein & Shakarchi | Needham | Eiderman |
|---|---|---|---|---|---|---|---|
| | **Part I — Holomorphic Functions** | | | | | | |
| 1 | The Complex Plane | drafted | 1.1–1.3 | 1, 2.1–2.3, 2.8, 11.4 | 1.1–1.2 | 1 | 1, 2 |
| 2 | Complex Differentiability | drafted | 2.1–2.3 | 4 | 1.2 | 4, 5 | 3 |
| 3 | Power Series and the Elementary Functions | drafted | 1.4, 4.1–4.3 | 3, 5, 7.1–7.3 | 1.2, 3.6 | 2 | 4.2–4.4, 6.1–6.4 |
| | **Part II — Cauchy's Theory** | | | | | | |
| 4 | Paths, Contour Integrals and the Winding Number | drafted | 3.1–3.3 | 2.4–2.7, 6, 7.4–7.8 | 1.3 | 7, 8 | 5.1 |
| 5 | Cauchy's Theorem | drafted | 3.4–3.5, 3.10 | 8, 9, 16 | 2.1–2.2, 3.5 | 8 | 5.2–5.3 |
| 6 | The Cauchy Integral Formula and Its Consequences | drafted | 3.6–3.9, 4.3–4.6 | 10 | 2.4–2.5 | 9 | 5.4, 6.4–6.5 |
| | **Part III — Singularities and Residues** | | | | | | |
| 7 | Laurent Series and Isolated Singularities | drafted | 4.7–4.8 | 11 | 3.1, 3.3 | 9 | 6.7, 7.1 |
| 8 | The Residue Theorem | drafted | 4.9 | 12.1–12.4 | 2.3, 3.2 | 8.6.5, 9.3, 11 | 7.2–7.3 |
| 9 | The Argument Principle | drafted | Ex. 4.46 | 12.5 | 3.4 | 7 | 7.4 |
| | **Part IV — Geometric Theory** | | | | | | |
| 10 | Harmonic Functions | drafted | 5.1–5.3 | 13.5 | 3.7, 8.1.3 | 12 | 3.2, 8.2–8.4 |
| 11 | Conformal Maps and the Riemann Mapping Theorem | drafted | 2.3 | 13.1–13.4 | 8 | 3, 6 | 4.1, 4.5, 8.1 |
| 12 | Analytic Continuation and Riemann Surfaces | drafted | 4.5 | 14 | 2.5.4, 3.6 | 2 | 4.2, 6.6 |
| | **Part V — Further Topics** | | | | | | |
| 13 | Entire and Meromorphic Functions | drafted | Ex. 4.6 | 6.11, 17.1 | 5, 6 | — | — |
| 14 | Fourier, Laplace and z-Transforms | drafted | — | 6.11, 12.3 | 4 | — | 9 |
| | **Appendix** | | | | | | |
| A | Results Used from the Other Books | drafted | — | — | — | — | — |

## Layout

```
book/
  main.tex            the book
  chapters.tex        one \include per chapter (generated)
  chapters/           one file per chapter
  solutions.tex       the solutions volume
  solutions/          one file of solutions per chapter
  essentials.tex      the Essentials volume (reads numbers from main.aux)
  essentials/         one file of Essentials per chapter
guides/               the reading guides
tex/                  packages and macros shared by all documents
STYLE.md              conventions
```

Build with `make` in `book/` (and `make solutions` for the solutions,
`make essentials` for the Essentials).

## Conventions

The same as the other books of the series: LaTeX with the shared macro
files, chapters ending with a sources box, a summary and exercises, full
solutions in a separate volume, and boxes linking the mathematics to
machine learning.
