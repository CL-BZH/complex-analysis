# Reading guides

One guide per textbook. A guide follows its textbook chapter by chapter and
does not explain the theory again (that is the job of the book in
`book/`). For each chapter it gives:

1. **Where it is in the book** — a table matching sections to chapters and
   results of the book;
2. **What the authors do differently** — definitions, proof strategies,
   notation, order of results;
3. **Points to watch** — conventions, misprints, missing hypotheses;
4. **Exercises** — each exercise restated in our own words and referred to
   by its number in the textbook.

| Guide | Textbook | Exercises | Status |
| --- | --- | --- | --- |
| `sasane-sasane/` | Sasane & Sasane, *A Friendly Approach to Complex Analysis*, 2nd edition, World Scientific, 2024 | Sasane and Sasane solve all their exercises at the end of their book; the guide lists every exercise, says what it asks and where the material is in the book, and points to their solutions | Chapters 1–5, drafted |
| `stewart-tall/` | Stewart & Tall, *Complex Analysis*, 2nd edition, Cambridge University Press, 2018 | Stewart and Tall give no solutions; the guide solves every exercise in full | Chapters 1–17, drafted |

A guide reads the chapter and result numbers of the book from
`book/main.aux`; its Makefile builds the book first.
