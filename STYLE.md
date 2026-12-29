# Style guide

Conventions shared by the book and its solutions volume. All environments
and macros are defined in `tex/style.tex`; the visual language is the one
of the companion books of the series (*Topology*, *Measure Theory*,
*Functional Analysis*). Documents use only the environments
listed here.

## Structure of a chapter of the book

```latex
\chapter{Title}
\label{ch:slug}
\chaptersubtitle{One-line subtitle}

\begin{chapterintro}
  One paragraph of motivation, then "You will learn" + itemize.
  \prerequisites{...}
\end{chapterintro}

\section{...}   % motivation, definitions, results with proofs, examples

\begin{sources} matching sections of the textbooks \end{sources}
\begin{chaptersummary} itemize of the key results \end{chaptersummary}

\section*{Exercises}
\addcontentsline{toc}{section}{Exercises}
\begin{exercise} ... \hint{...} \end{exercise}
```

Labels are prefixed with the chapter slug: `slug:sec:...`, `slug:def:...`,
`slug:thm:...`, `slug:ex:...`, `slug:fig:...`, `slug:exr:N`. Cross
references use `\cref`.

Each exercise has a solution in `book/solutions/NN-slug.tex`, introduced by
`\solution{slug:exr:name}`; the solutions volume reads the numbers from
`book/main.aux` (package `xr-hyper`, prefix `book-`).

## Structure of a chapter of the Essentials

One file per chapter of the book in `book/essentials/`, opened by
`\esschapter{chapter label}{title}{what to retain, in one or two
sentences}`, in one column. The boxes (defined in `tex/essentials.tex`)
take the stars and the label of the book result they restate:
`\begin{essthm}[stars]{Title}{label}`. `essdef`, `essthm`, `essex`,
`essproof` (the idea of a proof worth knowing, a few sentences) and
`essmethod[stars]{what it does}` (numbered `steps`) are followed by one
`esspitfall` box and one `essexercises` box per chapter. Rules:

- Every box is readable on its own, in full sentences: it states its
  setting ("Let $U$ be a domain and \dots") and all
  its hypotheses. The book reference in the corner is a pointer, never a
  prerequisite.
- A pitfall gives the counterexample itself; an exercise line says what
  the exercise shows.
- Stars: 3 core (statement by heart, and the proof idea if a box gives
  it), 2 working knowledge, 1 recognise, 0 reference. They are proposed
  from how often a result is cited later in the book and the solutions,
  then adjusted by hand and against the weight the result has in standard
  textbooks of the same level.
- Nothing that is not in the book.
- A box that summarises a section or an unnumbered paragraph of the book
  carries a label `slug:sec:name` or `slug:par:name`; its corner then
  reads "Section x.y, p. N".
- A box that fits on a page is not cut by a page break, and a heading is
  not left alone at the foot of a page:
  `\bookroom{<n>\baselineskip}` (defined in `tex/style.tex`) before the
  box, or before the heading above it, moves it whole to the next page.

## The textbooks

| Short name | Book |
|---|---|
| Sasane & Sasane | S. Maad Sasane and A. Sasane, *A Friendly Approach to Complex Analysis*, 2nd edition, World Scientific, 2024 |
| Stewart & Tall | I. Stewart and D. Tall, *Complex Analysis*, 2nd edition, Cambridge University Press, 2018 |
| Stein & Shakarchi | E. M. Stein and R. Shakarchi, *Complex Analysis* (Princeton Lectures in Analysis II), Princeton University Press, 2003 |
| Needham | T. Needham, *Visual Complex Analysis*, 25th anniversary edition, Oxford University Press, 2023 |
| Eiderman | V. Eiderman, *An Introduction to Complex Analysis and the Laplace Transform*, CRC Press, 2022 |

The `sources` box at the end of a chapter gives section numbers for Sasane
& Sasane and Stewart & Tall, and chapter (or section) numbers for the
others. Krantz, *A Guide to Complex Variables* (MAA), and Murphy, *Complex
Analysis: A Self-Study Guide*, were used as cross-checks only.

## Cross-references to the other books of the series

Results of *Topology* and *Measure Theory* are cited by name and chapter,
in the form "Baire's theorem (*Topology*, Chapter 10)", never re-proved.
Appendix A lists these results once, with their exact numbers in the other
book ("*Topology*, Theorem 9.6").

## Environments

| Environment | Use | Look |
|---|---|---|
| `theorem`, `proposition`, `lemma`, `corollary` | results that are proved | blue left bar |
| `definition` | definitions | green left bar |
| `example` | worked examples with numbers | orange left bar |
| `example*` | unnumbered worked example or counterexample, with a title; cited by title and page | orange left bar |
| `remark` | side comments | unboxed |
| `intuition` | what a definition or result says, in words | blue box "In words" |
| `keyidea` | the one thing to remember from a section | purple box |
| `pitfall` | common mistakes; misprints in a textbook | red box |
| `mlthread` | where the mathematics shows up in machine learning | teal box |
| `sources` | matching sections of the textbooks | brown box |
| `chapterintro`, `chaptersummary`, `chapterplan` | chapter frame | shaded / grey |
| `exercise` (+ `\hint`) | exercises of the book, numbered per chapter | plain |

## Notation

| Symbol | Macro | Meaning |
|---|---|---|
| $(3,1)$ versus $\begin{bmatrix}3\\1\end{bmatrix}$ | `bmatrix`, `bsmallmatrix` | a tuple (vector or point given by numbers): round brackets, commas; a matrix: square brackets, no commas. A vector has a column, it is not one: no transposed tuple, a column of numbers only in a product of matrices |
| $\operatorname{Re} z$, $\operatorname{Im} z$, $\bar z$ | `\Re`, `\Im`, `\conj` | real and imaginary parts, conjugate |
| $\mathbb D$, $\mathbb H$, $\widehat{\mathbb C}$ | `\D`, `\Hp`, `\Chat` | unit disc, upper half-plane, Riemann sphere |
| $B(a; r)$, $B[a; r]$ | `\ball{a}{r}`, `\cball{a}{r}` | open and closed discs |
| $\mathcal O(U)$ | `\Hol(U)` | holomorphic functions on an open set $U$ |
| $\operatorname{Log}$, $\operatorname{Arg}$ | `\Log`, `\Arg` | principal branches |
| $\operatorname{Res}(f, a)$ | `\Res` | residue |
| $n(\gamma; a)$ | `\wind{\gamma}{a}` | winding number |
| $\mathcal F$, $\mathcal L$ | `\Four`, `\Lap` | Fourier and Laplace transforms |

Where the textbooks use other symbols, the chapter that introduces a notion
gives the translation once.

## Writing

- Explain before formalizing: motivation, then definition, then result
  and proof, then a worked example with numbers.
- Clarity before elegance, in the book and its solutions: every step of a
  proof or computation is written out, including the ones a specialist
  would skip; a reader should never have to guess a detail. When a short,
  elegant argument and a longer, explicit one are both available, use the
  explicit one (the short one may follow, as a remark). Rigour is never
  traded for brevity or for readability: the explicit argument is a
  complete proof.
- A definition only defines. When a definition relies on a fact (the
  defined object is a topology, a quantity does not depend on a choice, a
  supremum is finite), the fact gets its own statement and proof, before
  the definition or right after it, and the definition refers to it.
- Every result that is stated is proved; a result that is only quoted is
  attributed.
- After a definition or a proof, say in words what it means.
- Computations are written first as an expression, then with the numbers;
  solutions restate the values they use.
- Each figure and caption stands on its own: what is needed is redrawn,
  and the caption says which earlier figure or example it relates to.
- Data of figures that are read quantitatively are computed by a script in
  `tools/`, not sketched by hand.
- Results used by the other books of the series keep stable labels, so
  that those books can cite them instead of proving them again.
- Prose over bullet lists; lists only for genuinely parallel items.
- In a titled list, the first item starts on the line after the title.
- Nothing is copied from the textbooks: statements, proofs and exercises
  are written in our own words, exercises are referred to by number, and a
  textbook is cited where it is followed.
- LaTeX sources are wrapped at 80 columns.
