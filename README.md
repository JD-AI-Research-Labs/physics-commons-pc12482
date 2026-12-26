# Which periods are forced in a plane Lorentz billiard?

A proposed solution by cyclic arc words to [Physics Commons PC-12482](https://openrsi.foundation/openrsi-physics/#commons/p/PC-12482), addressing [Khesin and Tabachnikov, Problem 3.9](https://arxiv.org/pdf/math/0608620#page=23) and [Tabachnikov, §3](https://amj.math.stonybrook.edu/pdf-Springer-final/014-0001-3.pdf#page=2).

**The parity of the primitive period matters.** Every even period occurs on every smooth strictly convex oval. For any prescribed finite bound there are smooth ovals of everywhere positive curvature with no spacelike or timelike orbit of any odd period up to that bound.

## The classification

Use metric $dx^2-dy^2$. Label the four open arcs between lightlike tangencies as follows. $L,R$ have timelike tangent and contain the minimum and maximum of $x$. $T,B$ have spacelike tangent and contain the maximum and minimum of $y$. For a spacelike orbit record its least period $n$ and its cyclic word of visited arcs, up to cyclic shift and reversal. Count geometric orbits with the same identifications. A trajectory that retraces after a normal reflection is allowed. All chords have positive length and every impact must be nonsingular.

**Arbitrary smooth strictly convex ovals, $n\ge3$.** No odd word is forced. For every even $n=2r$ exactly two words are universal,
$$
 L T^{r-1} R T^{r-1}\qquad\text{and}\qquad L B^{r-1} R B^{r-1}.
$$
Each forces at least one orbit and this bound is sharp for each word. These are the $m=1$ words below. This classification allows support lines with infinite contact order. For example, at period eight each of the additional $m=3$ words can be absent, even though it is forced under the following extra hypothesis.

**Finite contact.** The following longer list is complete if all four lightlike supporting lines have finite order of contact. In local tangent coordinates this means the first nonzero normal displacement has some finite even degree. It includes every oval with positive curvature at the lightlike points and every real analytic oval.

* **Odd $n$.** No forced word. In fact a single oval can exclude every odd spacelike period up to any prescribed bound.
* **Even $n$.** For each $1\le m<n/2$ coprime to $n$ there are two forced words. Each has $m$ visits to $L$, $m$ to $R$ and all $n-2m$ remaining visits to a single arc, either $T$ or $B$. Each word forces at least one geometric orbit. **One is sharp for each word.** No other words are forced.

Here is the word in order. On $\mathbb R/\mathbb Z$ visit $j m/n$ for $j=0,\ldots,n-1$. Write $L$ within circular distance $m/(2n)$ of 0, $R$ within that distance of $1/2$, and the selected arc otherwise. There are no ties for the stated even periods. The forced orbits can be taken to leave $L$ normally, reach $R$ normally after $n/2$ steps and retrace. Their usual directed winding count is $n/2$, since opposite traversals of a chord contribute one full circuit together.

For example, period four gives $LTRT$ and $LBRB$. Period eight adds the possibility $m=3$ to $m=1$. The total guaranteed by the list is $\varphi(n)$ spacelike orbits for even $n$, with $\varphi$ Euler's totient. **The total is sharp as well.** For any finite $N$ one smooth positively curved oval has exactly this many primitive spacelike orbits for every even $n$ from 4 to $N$ and none for odd $n$ from 3 to $N$. The example can depend on $N$.

**Scope of the bounds.** In the unrestricted smooth class the [infinitely flat counterexamples](full-flat.md) exclude each additional word separately. They do not determine the sharp simultaneous total in this class. The timelike results follow by $(x,y)\mapsto(y,x)$, with the arc labels carried along. The sharp total counts for even periods refer to one causal type at a time. For odd periods the [common counterexample](perturbation.md#7-a-single-oval-excluding-odd-periods-of-both-causal-types) covers both. If repetitions count, repeat the primitive words for divisors of $n$, including the two-bounce diameter for even $n$.

## Proof map

1. [Geometric setup and an elementary even-period construction](geometry.md). Optimize the two normal endpoints first. A minimum over ordered intermediate vertices then avoids the four singular points, even at zero curvature.
2. [The ellipse as a reference table](ellipse.md). The billiard has a circle of phases for each relevant invariant value. Null tangencies correspond to a formally repeated vertex. A sufficiently tall ellipse rules out all words outside the candidate list at any fixed even period.
3. [Continuation of normal trajectories](continuation.md). The normal shooting equation has nonzero degree modulo two for each candidate. A collision with a singular point would contradict the opposite endpoints of the retracing path.
4. [Perturbing a tall ellipse](perturbation.md). A smooth extension across the repeated vertex distinguishes genuine orbits from singular ones. For odd periods a deformation places every surviving periodic phase on a singularity. For even periods exactly one regular orbit per finite-contact word can remain.
5. [Infinitely flat lightlike tangencies](full-flat.md). Three families of smooth examples exclude every individual $m>1$ word. Two use incompatible adjacent slopes, and the third uses an exactly solvable parabolic limit of the reflection equations.

[Research notes and verification](log.md) include the scope of the comparison with earlier work. The proof is analytic and uses expert review. Two diagnostics are available with Python 3.11 and its standard library.

~~~sh
python3.11 -IB -W error verify.py
python3.11 -IB -W error diag.py
~~~

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
