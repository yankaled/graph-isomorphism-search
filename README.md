# Finding a graph isomorphism with one batch of decision queries

[Read the paper](one-batch.pdf) · [LaTeX source](one-batch.tex) · [Finite checks](check.py) · [Expected output](checks.txt)

Can we find an isomorphism between two graphs if we have to ask every yes-or-no question before seeing any answers? [Arvind, Beigel and Lozano](https://upcommons.upc.edu/bitstream/handle/2117/84914/R98-62.pdf#page=2) posed this question for ordinary graph isomorphism queries in 1998.

The manuscript gives a proposed deterministic polynomial-time reduction for finite simple graphs. One batch of graph isomorphism decisions suffices to recover generators of both automorphism groups and the lexicographically least isomorphism, or to report that the graphs are nonisomorphic.

## How the reduction works

The queries prescribe images of selected vertices. Their answers show which ordered tuples an isomorphism can match. The decoder uses this information to reconstruct a map in stages. Each stage works with a partition of the same space of ordered 38-tuples.

Lemma 3 explains why these tuples suffice. If a normal subgroup has the same orbits on ordered 38-tuples as the full permutation group, the quotient is solvable. Sections 4 and 5 give the two steps for lifting a map to a finer partition. Section 6 proves that the original batch contains all the information these steps need.

The query bound for two graphs on $n$ vertices each is $O(n^{3045})$. The large exponent limits the practical use of this construction.

## Reproduce the finite checks

Run the following commands with Python 3.8 or later. The script uses only the standard library.

```sh
python3 check.py
python3 check.py | diff -u checks.txt -
```

The script enumerates all 1,100 labeled simple graphs on zero through five vertices. It checks the stabilizer construction and lexicographic minimization using brute-force transporters. It also tests how to distinguish and adjust the two simple factors in the left and right actions of the alternating group on five letters. These checks cover selected steps of the proof. The script uses enumeration in place of the full polynomial-time decoder.

## Build the paper

Use pdfLaTeX with the packages listed in [the source](one-batch.tex), including the New TX fonts. Run twice to resolve cross-references.

```sh
mkdir -p build
pdflatex -halt-on-error -output-directory=build one-batch.tex
pdflatex -halt-on-error -output-directory=build one-batch.tex
```

The rebuilt paper is in `build/one-batch.pdf`.

## Acknowledgment and citation

This work was developed with assistance from OpenAI Codex.

[*Finding a graph isomorphism with one batch of decision queries*](one-batch.pdf). Research manuscript, 30 December 2026.
