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
- A box is not packed: one idea per paragraph, each step of a proof in a
  paragraph of its own, conditions as a list, the main formula displayed.
- Stars: 3 core (statement by heart, and the proof idea if a box gives
  it; at most about a quarter of the boxes), 2 working knowledge,
  1 recognise, 0 reference. They are proposed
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

Results of the other books are cited by the title of the book and, in
general, the number of the result or of its chapter, in the form "Cantor's
intersection theorem (*Topology*, Theorem 9.6)", never re-proved. The titles
have macros (`\topobook{}`, `\measurebook{}`, ...), which link to the latest
version of the book. Appendix A lists once the results that are used most,
and the page "The companion books" says what is used from each book.

## Environments

| Environment | Use | Look |
|---|---|---|
| `theorem`, `proposition`, `lemma`, `corollary` | results that are proved; a theorem only quoted has "(quoted)" in its title and its reference next to it | blue left bar |
| `definition` | definitions | green left bar |
| `example` | worked examples with numbers | orange left bar |
| `example*` | unnumbered worked example or counterexample, with a title and a `\pagelabel`; cited by title and page | orange left bar |
| `remark` | side comments | unboxed |
| `intuition` | what a definition or result says, in words | blue box "In words" |
| `keyidea` | the one thing to remember from a section | purple box |
| `pitfall` | common mistakes; misprints in a textbook | red box |
| `mlthread` | where the mathematics shows up in machine learning | teal box |
| `sources` | matching sections of the textbooks | brown box |
| `chapterintro`, `chaptersummary` | chapter frame | shaded / grey |
| `exercise` (+ `\hint`) | exercises of the book, numbered per chapter | plain |

## Unnumbered items, figures and page layout

- Results keep their numbers: a worked example, counterexample, contrast
  or warning added later goes in an unnumbered box (`example*` with a
  title, `pitfall`, `intuition`) or in a run-in `\paragraph{Title.}`.
- An unnumbered item that is cited gets `\pagelabel{slug:ex:name}`
  (`slug:box:name` for a box, `slug:par:name` for a paragraph) and is
  cited by its title and page, "the example ``Title''
  (p.~\pageref{slug:ex:name})"; in the solutions and the Essentials,
  `p.~\pageref*{book-slug:ex:name}`. Never by position ("the box
  after Lemma 2.3").
- Every figure is cited in the text (`\cref`), on the page where the
  figure is. Figures are placed where they are used: an in-place
  `minipage` with `\captionof{figure}`, or a float with `[H]` (package
  `float`). When the sentence that cites the figure could be separated
  from it by a page break, write it as `\figureintro{sentence}` right
  before the figure: the sentence and the figure then stay together.
- `\bookroom{length}` starts a new page unless that much room is left
  (the hard `\Needspace` of the package `needspace`); it keeps a
  statement and the figure that follows it together. No chapter-local
  layout macros, no raw `\penalty`/`\vskip`/`\newpage` in chapters.

## Notation

| Symbol | Macro | Meaning |
|---|---|---|
| $(3,1)$ versus $\begin{bmatrix}3\\1\end{bmatrix}$ | `bmatrix`, `bsmallmatrix` | a tuple (vector or point given by numbers): round brackets, commas; a matrix: square brackets, no commas. A vector has a column, it is not one: no transposed tuple, a column of numbers only in a product of matrices |
| $\operatorname{Re} z$, $\operatorname{Im} z$, $\bar z$ | `\Re`, `\Im`, `\conj` | real and imaginary parts, conjugate |
| $\mathbb D$, $\mathbb H$, $\widehat{\mathbb C}$ | `\D`, `\Hp`, `\Chat` | unit disc, upper half-plane, Riemann sphere |
| $B(a; r)$, $B[a; r]$ | `\ball{a}{r}`, `\cball{a}{r}` | open and closed discs |
| $A(c; r, R)$ | `A(c;r,R)` | open annulus $r<\lvert z-c\rvert<R$; $A(c;0,R)$ is the punctured disc |
| $\{\lvert z\rvert>R\}$ | | short for $\{z\in\mathbb C:\lvert z\rvert>R\}$ |
| $[z,w]$, $[z_0,\dots,z_n]$ | | segment (the path, and its trace), polygon |
| $C(c; r)$ | `C(c;r)` | circle run through once anticlockwise (a path) |
| $\gamma^*$, $\gamma^-$, $L(\gamma)$ | `\gamma^*`, `\gamma^-` | trace, reverse and length of a path |
| $\Gamma$, $C(0;R)-C(0;r)$ | | a cycle: formal sum of closed contours |
| $\partial T$ | | closed polygon that runs around a closed triangle $T$ |
| $\sigma$, $\chi$, $J$ | | stereographic projection, chordal metric, inversion $z\mapsto1/z$ of the sphere |
| $f^{(n)}$, $\partial f/\partial z$, $\partial f/\partial\bar z$ | | derivatives, Wirtinger derivatives |
| $\mathbb N$, $\mathbb N_0$ | `\N`, `\N_0` | $\{1,2,\dots\}$, $\{0,1,\dots\}$ |
| $A\subseteq B$, $\emptyset$ | `\subseteq`, `\emptyset` | inclusion, equality allowed; empty set (no `\subset`, no `\varnothing`) |
| $\mathcal O(U)$ | `\Hol(U)` | holomorphic functions on an open set $U$ |
| $\operatorname{Log}$, $\operatorname{Arg}$ | `\Log`, `\Arg` | principal branches; $\log x$ for $x>0$ is the natural logarithm, $L$ another branch |
| $\operatorname{Res}(f, a)$ | `\Res` | residue |
| $n(\gamma; a)$ | `\wind{\gamma}{a}` | winding number of $\gamma$ around $a$ |
| $\operatorname{ord}_a(f)$, $N_D(f)$ | `\ord` | order of $f$ at $a$; number of zeros of $f$ in $D$, with multiplicities |
| $\kappa$, $\varphi_a$ | | Cayley map $z\mapsto(z-i)/(z+i)$; automorphism $z\mapsto(z-a)/(1-\bar az)$ of the disc |
| $E_p$, $\psi$ | | elementary factor of Weierstrass; digamma function $\Gamma'/\Gamma$ |
| $\mathcal F$, $\mathcal L$ | `\Four`, `\Lap` | Fourier and Laplace transforms |

Where the textbooks use other symbols, the chapter that introduces a notion
gives the translation once.

## Words

One word for each notion, in the book, its solutions and its Essentials.

- A *domain* is a non-empty connected open set. *Region* is not a technical
  word here.
- A *path* is continuous; a *contour* is a piecewise smooth path, *smooth*
  meaning continuously differentiable. For functions we say *infinitely
  differentiable*.
- *Primitive*, not antiderivative. *Holomorphic*; *analytic* only for
  functions that are sums of power series and in *analytic continuation*.
- A function *without zeros* (not zero-free). The *zeros* of a function; the
  *roots* of a polynomial or of a number. *Limit point*, not accumulation
  point.
- *Uniform on every compact subset*, for limits of holomorphic functions.
- *Conformal at a point*: preserves oriented angles there. A *conformal
  equivalence* is a holomorphic bijection between open sets.
- *Maximum modulus principle* for the modulus of a holomorphic function,
  *maximum principle* for harmonic functions.
- *Slit plane*, *punctured plane*, *punctured disc*; *anticlockwise*.
- *Positive* is > 0, *non-negative* >= 0; *increasing* allows equality,
  *strictly increasing* does not.

## Writing

- Explain before formalising: motivation, then definition, then result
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
- The page is not packed: short paragraphs, one idea each; a new step, a new
  case or a new line of argument starts a new paragraph; a formula that
  carries the argument is displayed. The space between paragraphs is set in
  `tex/style.tex`; no `\medskip` by hand. A longer page count is no reason to
  shorten a text.
- A prime denotes a derivative only; a second object gets another letter, an
  index or a tilde.
- "if and only if" is written out; "endpoint" is one word; British spelling
  with -ise.
- The parts of a statement are numbered (i), (ii), (iii) by default, those of
  an example or an exercise (a), (b), (c), as they are cited. Inside a box or
  a list, where `\bookroom` has no effect, a figure and its text go into the
  environment `keeptogether`.
- A proof separated from its theorem by an example or a figure says whose
  proof it is: `\begin{proof}[Proof of \cref{...}]`.
- Prose over bullet lists; lists only for genuinely parallel items.
- In a titled list, the first item starts on the line after the title.
- Nothing is copied from the textbooks: statements, proofs and exercises
  are written in our own words, exercises are referred to by number, and a
  textbook is cited where it is followed.
- LaTeX sources are wrapped at 80 columns.
