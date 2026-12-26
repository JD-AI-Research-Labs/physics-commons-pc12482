# Infinite contact order and the exclusion of every word with more than one visit to each turning arc

This note uses the arc names and null coordinates of [the geometric setup](geometry.md). For a smooth strictly convex table in the set-theoretic sense, the finite-order hypothesis of the [continuation result](continuation.md) cannot simply be dropped. We give three constructions. Together they show that for every candidate with $m>1$ there is a smooth strictly convex table without that word. The table may depend on the word.

**Proposition.** There is one smooth strictly convex oval, with all four null supports of infinite contact order, on which no upper candidate word with $n/4<m<n/2$ occurs. In fact no periodic spacelike orbit using only $L,R,T$ has the consecutive pattern $R,L,T$ or its reverse. Reflection in the horizontal axis gives a separate counterexample for the corresponding lower words.

## A model arc

On $[0,1]$ set

$$
w(t)=\exp(-1/t^2)\quad(t>0),\qquad w(0)=0,\qquad
F(t)=\frac{\int_0^t w(s)\,ds}{\int_0^1 w(s)\,ds}.
$$

Define $f$ by the arc $(u,f(u))=(1-F(1-t),F(t))$. This is a regular smooth arc, with $f(0)=0$, $f(1)=1$ and

$$
 f'(u)=w(t)/w(1-t),\qquad f(1-f(u))=1-u.
$$

The derivative is strictly increasing on $(0,1)$. The graph is infinitely flat at the origin and is infinitely flat in the inverse chart at the other end.

We use two estimates with absolute constants. First, for sufficiently small $x,y>0$ with $1/2\le f(x)/f(y)\le2$, the ratio $f'(x)/f'(y)$ is bounded above and below by positive constants. To see this, the function $w(t)/\int_0^t w$ is decreasing. Its reciprocal is

$$
 \int_0^t w(t-s)/w(t)\,ds,
$$

which increases since $(\log w)'$ decreases. In the formula for $f'(u)/f(u)$ this decreasing factor is multiplied by a constant and by $1/w(1-t)$, which is bounded above and below near $t=0$. Thus for $x\le y$ in this range, $f'(x)/f'(y)$ is at least a constant times $f(x)/f(y)$ and at most one.

Second, near zero $f'(x)^2\le C f(x)$, since $f''$ is bounded there and $(f'^2)'=2 f'f''$. The constants below in the first two examples can depend on $f$ but are independent of the scale $M$.

## The table

For $M\ge2$ use these four closed arcs in the $(u,v)$ plane, with $0\le x\le1$ in each row.

| arc | $u$ | $v$ |
|---|---|---|
| $T$ | $x$ | $f(x)$ |
| $L$ | $-Mx$ | $f(x)/2$ |
| $R$ | $1-f(x)$ | $1+x/M$ |
| $B$ | $-M+Mf(x)$ | $1/2+(1/2+1/M)x$ |

They join at $(0,0)$, $(1,1)$, $(0,1+1/M)$ and $(-M,1/2)$. Each is a nonsingular affine image of the model arc. At every junction the two pieces are graphs over the common tangent with all derivatives of the normal displacement zero, hence the joined curve is smooth. The lower graph $L\cup T$ is strictly convex, the upper graph $B\cup R$ strictly concave, and the common left and right tangencies are vertical. This gives a strictly convex oval. Its four null tangencies are exactly these junctions.

## Why the pattern is impossible

For a spacelike chord let its slope be $\Delta v/\Delta u>0$. At an impact with tangent slope $b$ the product of adjacent chord slopes is $b^2$. Indeed Lorentz reflection fixes the direction $(1,b)$ and negates the normal $(1,-b)$, sending $(U,V)$ to $(V/b,bU)$.

Suppose a path using only the three stated arcs goes from $R$ to $L$ to $q=(u,f(u))\in T$. Put $t=f'(u)$. Let $\ell$ and $r$ be the incoming and outgoing slopes at $q$. We will show

$$
 \ell\le\frac{C_1}{M}\min(1,t^2),\qquad
 r\le C_2\max(1,t^2).
$$

For the first inequality write the $L$ point as $(-Mx,f(x)/2)$. Its preceding chord from $R$ has slope at least $1/[2(M+1)]$ by the coordinate ranges. Thus reflection there gives

$$
 \ell\le\frac{M+1}{2M^2} f'(x)^2,\qquad f(x)<2f(u).
$$

For small $u$ the first model estimate and monotonicity give $f'(x)\le C t$, using the estimate only if $x>u$. Away from $u=0$ we need just $\ell=O(1/M)$. For $x\le1/2$ this follows from the same reflection bound and for $x>1/2$ directly from $\ell\le1/(Mx)$.

For the other inequality put $z=1-f(u)$, so $1-u=f(z)$ and $f'(z)=1/t$. The next hit goes rightward. If it is on $T$, convexity bounds $r$ by the slope from $q$ to $(1,1)$, namely $z/f(z)$. This ratio is bounded on every interval $[\delta,1]$ for $0<\delta<1$, and near $z=0$ it is at most $C/f'(z)^2$ by the second model estimate.

Otherwise the next hit is $(1-f(y),1+y/M)\in R$, with $0<y<z$, and

$$
 r=\frac{z+y/M}{f(z)-f(y)} .
$$

If $f(y)\le f(z)/2$, this is at most $4z/f(z)$ as required. If $f(y)>f(z)/2$, we have $f'(y)\ge c\min(1,f'(z))$ by the first estimate near zero and monotonicity elsewhere. The next chord from this $R$ point has slope at least $1/[2(M+1)]$ if it goes to $L$. If it goes to another $T$ point $(u',f(u'))$, its slope is at least $(1-f(u'))/(1-u')\ge1$ by convexity. These are all cases because the motion is now leftward. Reflection at $R$ gives

$$
 r\le\frac{2(M+1)}{M^2 f'(y)^2}\le C_2\max(1,t^2).
$$

Consequently $\ell r<t^2$ for all sufficiently large $M$, contradicting reflection at $q$. Reversibility also excludes $T,L,R$.

## Applying the obstruction

For a candidate word with $m>n/4$, there are $2m$ turns and just $n-2m$ copies of $T$, so some maximal block of consecutive turns has length at least two. The turns alternate. If an end of this block is $L$, one of the forbidden patterns occurs. Otherwise shift the word by $n/2$ steps. Since $m$ is odd, this adds $1/2$ in the phase convention and exchanges $L$ and $R$ while keeping $T$. The shifted block therefore has $L$ at its ends, again impossible.

In particular the $n=8,m=3$ upper word is absent. This argument makes no exclusion for $m\le n/4$.

## A second exclusion using an asymmetric table

A different table excludes every upper candidate with $4m<n<6m$. Keep $T$ and $L$ above. Replace the other two rows by

| arc | $u$ | $v$ |
|---|---|---|
| $R$ | $1-f(x)$ | $1+Hx$ |
| $B$ | $-M+Mf(x)$ | $1/2+(1/2+H)x$ |

Here $M$ will be large and fixed, then $H$ sufficiently large depending on $M$. The top junction is now $(0,1+H)$. Smoothness and strict convexity follow as before.

We exclude the pattern $T,T,L,T,R,T$ on periodic trajectories using only $L,R,T$. Write the central four hits as $q_1,p,q,p'$ on $T,L,T,R$ and the final one as $q'$. Write

$$
 q_1=(u_1,f(u_1)),\quad p=(-Mx,f(x)/2),\quad
 q=(u,f(u)),\quad p'=(1-f(y),1+Hy),\quad q'=(u',f(u')).
$$

Let $\ell_1,\ell$ denote the slopes immediately before and after $p$, and $r,r'$ those before and after $p'$.

**The hit $q$ is close to $(0,0)$ and $r$ stays bounded for fixed $M$.** The reversed path starts at $p$ towards $q_1$ and then another $T$. The bound for a second $T$ in the preceding proof and reflection at $q_1$ give

$$
 \ell_1\ge c\min(1,f'(u_1)^2),\qquad \ell_1\le\frac1{Mx}.
$$

Thus $x\to0$ as $M\to\infty$ uniformly over all such paths, since if $x$ were bounded below, $f(u_1)>f(x)/2$ would keep $u_1$ bounded below too. For large $M$, $f'(x)\le C\min(1,f'(u_1))$ by the first model estimate and monotonicity. Reflection at $p$ gives

$$
 \ell=\frac{f'(x)^2}{4M^2\ell_1}\le\frac{C'}{M^2},\qquad
 f(u)\le f(x)/2+(M+1)C'/M^2.
$$

Choose $M$ so large that $u$ always lies in the region of the second model estimate, independently of $H$, and fix it. If $f(x)\le f(u)$ then

$$
 r=\frac{f'(u)^2}{\ell}
   \le 2(M+1)\frac{f'(u)^2}{f(u)}.
$$

Otherwise $f'(x)>f'(u)$, so $r\le4M^2\ell_1\le4M^2$, using $\ell_1\le f(u_1)/u_1\le1$. Either way $r\le C_M$ independently of $H$.

**The hit $q'$ cannot reflect.** Suppose such paths exist for arbitrarily large $H$. Then $Hy\le r\le C_M$ by the slope from $q$ to $p'$, hence $y\to0$. Put $z=1-f(u')$. The rightward chord from $q'$ to $p'$ has $0<y<z$, and reflection at $p'$ gives

$$
 \frac{f(z)-f(y)}{z+Hy}=\frac1{r'}=\frac{r f'(y)^2}{H^2}.
$$

The denominator $z+Hy$ is bounded, so $z\to0$ and $q'\to(1,1)$. The outgoing slope at $q'$ must then be

$$
 \frac{f'(u')^2}{r'}=\frac{r f'(y)^2}{H^2 f'(z)^2}\le\frac{C_M}{H^2}.
$$

Yet a leftward chord from $q'$ to $L$ has slope at least $1/[4(M+1)]$ for large $H$, and one to another $T$ has slope at least $f(u')/u'$ by convexity. These are all possibilities. This contradiction proves the exclusion.

Finally the phase words have turn indices equal to the nearest integers to $j n/(2m)$ as $j$ runs over the integers. This is precisely the phase distance criterion, and there are no ties because $n$ is even and $m$ odd. In the stated range successive gaps are two or three and both occur. Take a gap of three followed by a gap of two. By shifting half a period if needed, make the shared turn $L$. The two $T$ hits before this $L$, the one hit between it and the next $R$, and at least one $T$ after $R$ give the excluded pattern. As before a separate reflected example works for lower candidates.

## The remaining words with at least two intervening hits

We now exclude every upper candidate with $1<m<n/6$. The example may depend on the word. As before, reflecting the table gives the lower exclusion. This completes the list of counterexamples for $m>1$, since equality at $n=4m$ or $n=6m$ is incompatible with coprimality for such $m$.

Put $k=\lfloor n/(2m)\rfloor-1\ge2$. The turn-index formula above shows that the runs of consecutive $T$ hits between turns have lengths $k$ or $k+1$. Both occur, since $m$ does not divide $n$. After a half-period shift if necessary, there is an $L$ turn with runs of different lengths on its two sides.

The idea is to approach the parabola $v=u^2$ on $T$ and a slightly stretched parabola on $L$. A long $R$ side forces the last hit of each run, read from $L$ to $R$, to approach the common endpoint of $T,R$. The parabolic reflection equations then determine the possible initial hits for each run length. Infinite flatness allows us to change the horizontal scale on just one side of the junction between $L$ and $T$.

### A smooth family

Take $M=\sqrt{1+1/k}$. For $0<e<1/2$ and $0<s\le1$ let

$$
 V_e(s)=s^2\exp[-e(s^{-1}-1)],\qquad
 K_e(s)=s^{1+e}\exp[-e(s^{-e}-1)] .
$$

Extend both functions by zero at zero. They are infinitely flat there, strictly increasing and strictly convex on $(0,1]$. For example, for $h(s)=s^a\exp[-e(s^{-b}-1)]$ the sign of $h''$ is that of $a(a-1)+(2a-1-b)w+w^2$ with $w=ebs^{-b}$.

In this section write $f=f_e$ for the graph function given by

$$
 (u,f(u))=(1-K_e(1-s),V_e(s)),\qquad g(z)=1-f^{-1}(1-z).
$$

Both $f$ and $g$ are strictly increasing and strictly convex, smooth and infinitely flat at zero. They have vertical tangent at one with a smooth flat inverse chart. The arc is regular through its endpoints. Use the table

| arc | $u$ | $v$ |
|---|---|---|
| $T$ | $x$ | $f(x)$ |
| $L$ | $-Mx$ | $f(x)$ |
| $R$ | $1-g(x)$ | $1+Hx$ |
| $B$ | $-M+Mf(x)$ | $1+Hx$ |

Here $0\le x\le1$ and $H=1/e$. The same tangent-chart and convexity checks as before give a smooth strictly convex table with four infinitely flat null supports.

We record the estimates needed as $e\downarrow0$.

1. The graphs $f$ converge uniformly to $u^2$ on $[0,1]$ and in $C^1$ on compact subintervals of $(0,1)$. Indeed $K_e,V_e$ converge uniformly to $s,s^2$ respectively by monotonicity in $s$ and continuity of the limits, and their derivatives converge locally away from zero.
2. On a fixed neighborhood of $u=0$ we have $0\le f''(u)\le C$ uniformly. In the definition, $1-K_e(1-s)$ has derivative bounded below there and bounded second derivative. Also $V_e''(s)=\exp[-e(s^{-1}-1)]\,(2+2e/s+(e/s)^2)$ stays bounded. Hence $f'(u)^2\le2Cf(u)$ near zero.
3. At the other end,

$$
 \liminf_{\substack{e\downarrow0\\u\to1}}
 \frac{f'(u)^2(1-u)}{1-f(u)}\ \ge\ 2.
$$

Indeed for $z=1-s$ and $a=e z^{-e}$,

$$
 \frac{z K_e'(z)^2}{K_e(z)}
 =z^e\exp(e-a)(1+e+ea)^2\le\exp(e)(1+e)^2 .
$$

The last inequality follows by differentiating $\exp(-a)(1+e+ea)^2$ in $a\ge0$. Now $u\to1$ implies $s\to1$, and $V_e'(s)\to2$, $(1-V_e(s))/(1-s)\to2$ by uniform convergence of the derivative near one. Substitution proves the estimate.

### Which hits can collapse?

Suppose a sequence of the specified orbits exists with $e\downarrow0$. Pass to subsequences so the arc parameters converge. Read each run in the direction from $L$ to $R$, reversing the path locally if needed. Its coordinates on $T$ are $0<u_1<\cdots<u_j<1$, with $j=k$ or $k+1$.

At the last hit $u=u_j$ denote the incoming slope by $a$ and the slope towards $R$ by $b$. Since there is a previous hit on $T$,

$$
 a\ge f(u)/u,\qquad
 1\le(1-f(u))/(1-u)\le b=f'(u)^2/a .
$$

By estimate 2 this excludes $u\to0$, so $a$ stays bounded below by a positive constant. Use $a',b'$ for the analogous slopes on the other side of the same $R$ turn, also with $a'$ bounded below. At $(1-g(y),1+Hy)$ reflection gives $bb'=H^2/g'(y)^2$. With $z=1-f(u)$ we have $y<z$ and $g'(z)=1/f'(u)$. Hence

$$
 a=\frac{b' g'(y)^2}{H^2g'(z)^2}\le\frac{b'}{H^2}.
$$

Thus $b'$ diverges, and so does $b$ by exchange. It follows that $u_j\to1$ by estimate 1.

No earlier hit can tend to one. Otherwise take the first such hit $u$. Its incoming slope has limit strictly less than two. From a preceding $T$ with limiting coordinate $v<1$ the limit is $1+v$, and from $L$ the slope is at most $f(u)/u\le1$. Yet the outgoing chord towards another $T$ has slope at most $(1-f(u))/(1-u)$. Reflection and estimate 3 force the incoming slope to have lower limit at least two.

Likewise only $u_1$ can tend to zero. At any later hit $u\to0$ the preceding $T$ gives incoming slope at least $f(u)/u$, so the outgoing slope tends to zero by estimate 2. A following $T$ would then also have to tend to zero by estimate 1, contradicting the last-hit limit after iteration.

### Matching the two runs at $L$

Use the same letters for limiting coordinates in the rest of the proof, specifying when a calculation precedes passage to the limit. Write the shared $L$ point as $(-Mx,f(x))$. Its parameter stays away from one because $x<u_1$ on either side. Denote the two first chord slopes from this point by $\ell,\ell'$.

For a run of length $j$ with positive limiting $u_1$, the outgoing slope from $u_1$ tends to $u_1+u_2$. Thus $\ell$ has a positive limit by reflection, and $\ell\le u_1$ in the limit. There is a unique $c\in(0,1]$ with $\ell/u_1=2c/(1+c)$. The limiting equations give

$$
 u_i=A_j(c)(i-1+c)(i+c),\qquad
 \ell=2A_j(c)c^2,\qquad
 A_j(c)=\frac{1}{(j-1+c)(j+c)} .
$$

Indeed $u_{i+1}+u_i$ is the outgoing slope, and the product with the incoming slope is $4u_i^2$ for $i<j$. Starting with the ratio defining $c$, the displayed quadratic sequence satisfies this recurrence and is uniquely determined up to scale. The terminal condition $u_j=1$ fixes the scale. This reasoning also covers a limiting secant between coincident interior points, since the slopes converge to the derivative by estimate 1.

First suppose $x>0$. Both first coordinates are positive. Denote the parameters on the runs $k,k+1$ by $c,d$, and put $A=A_k(c)$, $B=A_{k+1}(d)$. Reflection at $L$ and the left chord equation give

$$
 x=M\sqrt{AB}\,cd,\qquad
 u_1^2-x^2=\ell(u_1+Mx).
$$

Substitution on each side yields

$$
 A(1-c^2)=M^2 B d^2+2Mx,\qquad
 B(1-d^2)=M^2 A c^2+2Mx .
$$

Subtracting,

$$
 A[1+(M^2-1)c^2]=B[1+(M^2-1)d^2].
$$

If $c\ge d$ this is impossible since $A>B$ and the left bracket is at least the right one. If $c<d$ then

$$
 \frac{A}{B} >\frac{k+1+d}{k-1+d}\ge\frac{k+2}{k}>M^2,
$$

whereas the ratio of the right bracket to the left is at most $M^2$.

It remains to exclude $x=0$. At least one first coordinate must then vanish, since otherwise the product of the slopes would have positive limit while the squared tangent slope at $L$ tends to zero. Suppose the vanishing first hit belongs to the run of length $j$, the other length being $j'$. Write $b_1$ for the outgoing slope at $u_1$. Its limit $u_2$ is positive. Before taking limits we have

$$
 0\le f'(u_1)^2-f'(x)^2
 \le 2C(f(u_1)-f(x))
 =2C(u_1+Mx) f'(u_1)^2/b_1
$$

by estimate 2 and reflection. Consequently $f'(x)/f'(u_1)\to1$. Reflection at $L$ gives the other slope

$$
 \ell'=\frac{b_1}{M^2}\left(\frac{f'(x)}{f'(u_1)}\right)^2
 \longrightarrow u_2/M^2>0 .
$$

The other first hit therefore has positive limiting coordinate, equal to the limit of $\ell'$ since $x\to0$. Its parameter is $1$, so $\ell'\to 2/[j'(j'+1)]$. On the vanishing side, start the recurrence at $u_2$ with incoming slope $u_2$, hence parameter $1$ and length $j-1$. This gives $u_2=2/[(j-1)j]$, valid also when $j=2$ and $u_2=1$. We would need

$$
 M^2=\frac{j'(j'+1)}{(j-1)j}
 \ \in\ \left\{1,\frac{(k+1)(k+2)}{(k-1)k}\right\}.
$$

Neither value equals $M^2=1+1/k$. Thus no sequence of the specified orbits can exist as $e\downarrow0$. Every sufficiently small positive $e$ supplies the claimed smooth counterexample.
