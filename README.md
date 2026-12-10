# Repetition and seed dependence in a decimal concatenation sequence

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A327246](https://oeis.org/A327246) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　桁数と出現回数を連結する数列の初期値非依存説を反証し、各桁数の総出現回数と最初に重複する値 211 を決定。

## Questions

[OEIS A327246](https://oeis.org/A327246) starts at zero. If the current term has $j$ digits and this is the $k$th visit to length $j$, write the next term by concatenating the decimal expansions of $j$ and $k$. Zero has one digit. The entry records an empirical claim that the trajectory from 21 onward is independent of the initial value. It also raises the problem of determining repeated outputs.

**Results.** Every nonnegative seed generates 21 on the first visit to length two. Align the trajectories at this generated 21. In particular, for seed 21 the alignment starts at the second term of $21,21,22,\ldots$. The entire trajectory from that point agrees with the zero seed precisely for seeds with one or two digits. For the zero seed the first output to repeat is 211. Every output has finite multiplicity, and these multiplicities are unbounded. We give an exact finite procedure for computing them.

## Total visits to a length

Let $d(j)$ denote decimal length and let $C_s$ count all visits to length $s$ in the zero-seeded sequence. At the $k$th visit to length $j$ the next length is $d(j)+d(k)$. Therefore each fixed $s$ is visited finitely often. Indeed only finitely many pairs of positive integers have $d(j)+d(k)=s$, and each pair is used at most once.

In particular lengths are unbounded and tend to infinity. No length can be skipped when a new record is set. At a first visit to $j$, the next length is $d(j)+1\le j+1$. At a subsequent visit, the next length exceeds the successor length of the preceding visit to $j$ by at most one. This proves that every positive length is reached.

For $s\ge2$, each of the $9\cdot10^{s-2}$ integers $j$ having $s-1$ digits contributes a successor of length $s$ on its first visit. Consequently

$$
C_s\ge9\cdot10^{s-2}.
$$

Write $h_{s,j}=10^{s-d(j)-1}$ when $d(j)<s$. Then $k$ yields a successor of length $s$ exactly when $h_{s,j}\le k<10h_{s,j}$. For $j>s$, the lower bound on $C_j$ exceeds the upper endpoint since $9\cdot10^{j-2}\ge9\cdot10^{s-1}$ and $10h_{s,j}\le10^{s-1}$. For $j=s$ the lower bound reaches at least $h_{s,s}$. From that visit onward every visit produces another visit to the same length until the whole interval is exhausted. This proves saturation for all eligible $j\ge s$.

There are $81(s-1)10^{s-2}$ possible pairs before imposing the visit constraints, by choosing the position of the decimal split and requiring both initial digits to be nonzero. Subtracting the unused pairs yields $C_1=1$ and

$$
C_s=81(s-1)10^{s-2}
-\sum_{j=1}^{s-1}\left(9h_{s,j}
-\min\{9h_{s,j},\max(0,C_j-h_{s,j}+1)\}\right).
$$

This recurrence starts with $1,73,1504,22500,297505,3702501$. Since the correction uses at most $d(s)$ different split positions, it is $O(10^{s-2}\log s)$, giving $C_s\sim81s10^{s-2}$.

## Every output and the first repetition

Split a positive decimal word at each internal position with a nonzero digit immediately after the split. Interpret the prefix as $j$ and the suffix as $k$. Its multiplicity equals the number of these splits satisfying $k\le C_j$, since exactly those visit pairs occur. The initial zero occurs once. This rule proves finiteness, and words of $2r$ ones have at least $r$ representations for $r\ge2$. For any split with prefix length at least $r$, the prefix value $j$ is at least $10^{r-1}$ and $C_j\ge9\cdot10^{j-2}>10^r$.

Before any visit to length 21 the available prefixes are $1,\ldots,20$. A collision needs one prefix to be a proper prefix of another. The prefix 1 produces only 11, too short to collide with an output of a two-digit prefix. The only longer available prefix beginning with 2 is 20, whose zero cannot start a suffix. Thus there has been no repetition. The first visit to length 21 produces 211. The same output already occurred from visit 11 to length 2, as seen in the opening terms $0,11,21,\ldots,29,210,31,211$. This proves the chronological claim without simulating the wait for 21 digits.

## The seed observation

For a seed of length $j>2$, the first-visit map $j\mapsto d(j)+1$ strictly decreases until reaching 2. The first visit to length 2 produces 21. Seeds with one or two digits also reach 21 and have identical subsequent counts in every relevant length, since no future term has length one.

For a seed longer than two digits, let $j_0\ge3$ be the smallest length above 2 visited on this initial descent. At 21 the length-2 count agrees with the baseline, but $j_0$ has already been visited once. Until the baseline first reaches $j_0$ the two paths aligned at 21 agree, because record lengths cannot skip $j_0$. Their next outputs then differ in the visit index, 1 versus 2. For example, 0 and 100 lead from 21 through 29 and 210 to 31 and 32 respectively. This disproves independence as stated. It makes no assertion about eventual agreement after some other alignment.

## Checks and status

`python3 -I -B verify.py` tests the counterexample, checks short-word multiplicities, and sums the incoming visit ranges explicitly for lengths through five. The proof establishes that each required visit occurs. Searches on 10 December 2026 for A327246, its trajectory and its repetition question, including Left to Solve issues and pull requests, found no earlier analysis settling these claims. Priority is unverified.
