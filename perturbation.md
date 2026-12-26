# Removing odd periods and proving sharpness

Use the [ellipse notation and equations (1)–(3)](ellipse.md). We construct a single table realizing the sharp counts for all periods from 3 to any prescribed bound. All examples can have strictly positive curvature everywhere.

## 1. Which limits have to be considered?

Fix a period bound $N$ and take a reference ellipse so tall that every primitive spacelike orbit of period $3\le n\le N$ on a sufficiently close table lies strictly on the upper or lower side, with a uniform positive separation from $y=0$. This is the height argument at the end of the ellipse calculation. Use the centrally symmetric deformation
$$
 \gamma_\epsilon(\phi)=(1+\epsilon f(\phi))\gamma(\phi),\qquad f(\phi+\pi)=f(\phi)
$$
with fixed smooth $f$. Smoothness and positive curvature persist for small $|\epsilon|$. It suffices to study upper orbits.

Take a sequence of such orbits with $\epsilon\to0$, fixing the period on a subsequence. The ratio of $J$ at the endpoints of every chord tends uniformly to one. Indeed each absolute determinant divided by $2\sin^2((\psi-\phi)/2)$ extends smoothly and positively through the diagonal, by curvature, and both equal $d$ after this division at $\epsilon=0$. Thus the $J$'s have a common limit in $[0,\infty]$ on a subsequence. Zero would force all chords to shrink, impossible since the path must have turns on both $L,R$.

**An infinite limit is impossible.** For such a chord write $A=u'\Delta v$, $B=v'\Delta u$ at either endpoint. Then
$$
 \frac{|AB|}{|A-B|^2}=\frac{|u'v'|}{2J}\to0 .
$$
Thus one of $A,B$ dominates the other by a diverging factor, passing to subsequences. The same term dominates at both ends. For a chord with distinct limiting endpoints it is a null chord in the limit, and the tangent determinant stays nonzero. For a shrinking chord the limiting tangent is null and $D^2=o(|\psi-\phi|^4)$ in a local chart. At a horizontal tangent $\Delta v=o(|\psi-\phi|^3)$, while the absolute determinants are of quadratic order, so $B$ dominates at both ends. The vertical case has $A$ dominant. Since the sign of the determinant changes from start to finish while momentum agrees across reflections, the dominant term must alternate between successive edges.

On the reference ellipse the two families of limiting null chords, including tangencies, have
$$
 \phi+\psi=\pi/2\ \pm\arccos b\pmod{2\pi}.
$$
Each sign represents one null direction, also for the limiting tangent case, by the ellipse parametrization. The alternating rule therefore gives a fixed nonzero rotation by $\pm2\arccos b$ every two steps. No finite orbit of this rotation lies in the open upper semicircle.

With finite positive limiting $J$ the calculation of [shrinking edges](continuation.md) applies. Thus the limit is an extended ellipse orbit, possibly with formal repeated vertices. It lies on a level $0<k<1/(1-b)$ by the upper-side argument in [the reference calculation](ellipse.md). In particular $n\alpha(k)$ is an integer. There are finitely many such resonances for the chosen bound.

The number of visits to $L$ in the original orbit determines this integer even when the limit is singular. Each formal pair straddles the corresponding null point in the approximating orbit, hence contributes exactly one turn and one $T$. In the limiting phase circle this is the same count as taking the turn intervals to be half open. Their lengths are one translation step each. The $n$ equally stepped phases, including multiplicity if the rotation is reducible, therefore give $n\alpha(k)$ visits each to $L$ and $R$.

## 2. A smooth local map at the forbidden edges

Write $F_\epsilon$ for the extended billiard step in $(\phi,P)$. Smooth dependence on $\epsilon$ and on the state holds at every nonzero edge of the reference orbit, including an edge with a lightlike endpoint whenever the unit direction is finite. At the start, the equation for the direction from $P$ has nonzero derivative with respect to the velocity rapidity, proportional to the tangent determinant of the unit velocity. At the target the intersection is transverse.

For a zero edge, use a local signed increment $l=\psi-\phi$. Write
$$
 (a_1,a_2)=w/l,\qquad
 g=\det(\gamma_\epsilon'(\phi),w)/l^2,\qquad
 J=2P^2-2u'(\phi)v'(\phi).
$$
The divided differences extend smoothly with $g>0$. The equation
$$
 a_1a_2=l^2g^2/(2J)
$$
determines $l$ smoothly at the formal edge. The derivative of the left side in $l$ there is $\tfrac12(u'v')'$, nonzero by curvature. For $l\ne0$ this gives a spacelike chord. For the momentum with tangent $t$ at either endpoint the expression
$$
 \sqrt{J/2}\left[
 \frac{lg}{J}+
 \frac{(t_u-a_1)a_2+(t_v-a_2)a_1}{lg}
 \right]
$$
is smooth, by division of differences. It equals the chord momentum because $D=l^2g/\sqrt{2J}$. At $l=0$ the two values are opposite, and the starting value agrees with the prescribed sign by the branch chosen at the reference edge. Its square is fixed by $J$, so the starting momentum is indeed $P$ throughout this neighborhood.

This gives a smooth local extension, reversible under $I$, by agreement on the dense regular states. The repeated edge occurs precisely at the varying lightlike point with the appropriate sign of $P$. It sends the state to its reversal. We use these formal paths only to locate zeros of the periodicity equations. They are excluded from the final orbit count.

## 3. First variation and isolation of periodic phases

Use the reference coordinates $z=s/(4K)$ modulo one and $k=J/d^2$ of the undeformed ellipse as a fixed smooth chart on a band around a resonant level. These coordinates are smooth at $P=0$ by the transversal section $\theta=0,P>0$ and the regular phase flow. Write $k_*$ for a level where $n\alpha(k_*)=m$. With the natural lift in the first component,
$$
 F_\epsilon^n(z,k)=
 (z+n\alpha(k)+O(\epsilon),\ k+\epsilon M(z,k)+O(\epsilon^2)).
$$
The expansions are smooth locally, including at the formal edges. The horizontal fixed-point equation after subtracting $m$ has nonzero $k$ derivative at zero perturbation. Divide the vertical displacement by $\epsilon$ and extend smoothly to zero. If $M(\cdot,k_*)$ has only simple zeros, there is exactly one local fixed-point branch near each and none elsewhere on the level, by compactness and the implicit function theorem.

To evaluate $M$, first take a regular reference orbit of phase $s$ at this level. In
$$
 W(s)=\sum_{j=0}^{n-1}
 \left.\partial_\epsilon D_\epsilon(\phi_j,\phi_{j+1})\right|_{\epsilon=0}
$$
the vertices are held fixed in parameter. Then
$$
 M(z,k_*)=\frac4{d^2}\frac{dW}{ds}. \tag{4}
$$
For a direct proof, differentiate the actual broken-path length along the initial phase and the deformation. The endpoint variation formula is $P_n\,d\phi_n-P_0\,d\phi_0$ when varying only the path, by cancellation at intermediate reflections. At zero deformation the final state equals the initial state. If $(X,Y)$ is the derivative of the final state in $\epsilon$ with initial state fixed, equality of mixed derivatives gives
$$
 W'=Y\dot\phi-\dot P X.
$$
Indeed the derivative in $\epsilon$ of the length is $W+P X$ there. Using $\dot\phi=P$, $\dot P=\cos 2\phi/2$ and $d^2 k=2P^2-\sin 2\phi+b$ gives (4).

Take $f(\phi)=(\sin 2\phi-b)\,g_0(\phi)$. The contribution at vertex $\phi$ to $W$ is
$$
 -d^2\sqrt{2k_*}\,g_0(\phi).
$$
To check the factor, let $p=(\Delta v,\Delta u)/(2D)$ be the unit covector. At the vertex $p_{\rm in}-p_{\rm out}$ annihilates the tangent. On the vector $(u',-v')$ it has value $-d\sqrt{2k_*}$, by the two determinants. Hence it is $d\sqrt{2k_*}(-v',u')/(\sin2\phi-b)$. Pair with $f\gamma$ and use $\det(\gamma,\gamma')=d$. The resulting sum of smooth $g_0(\phi_j)$ extends across the finitely many singular phases, so (4) holds there by continuity.

## 4. Which zeros stay singular?

In normalized phase the reversal is $z\mapsto 1/2-z$ and the normal phases are $z=\pm1/4$. The initial phases for a formal edge are
$$
 z_c=\pm 1/4-\alpha(k)/2\pmod1 .
$$
Indeed the step from there is the reversal. A formal initial state at the perturbed table can be parameterized smoothly by a variable equal to $k$ at $\epsilon=0$, keeping the correct sign of $P$ at its moving null point.

* For odd $n$ start at this state $x$ with $F_\epsilon x=I x$. Impose $P=0$ at step $(n+1)/2$. At $\epsilon=0$ the phase there is $\pm1/4+n\alpha(k)/2$, a normal phase at resonance, crossing transversely since $\alpha'>0$. This gives a nearby branch by the implicit function theorem. Reversibility makes it $n$-periodic. In fact $I F_\epsilon^j x=F_\epsilon^{1-j}x$.
* For even $n$ and odd $m$ impose a second formal edge after $n/2$ steps, at the opposite null endpoint. In the reference table the difference from the target formal-edge phase is $n\alpha(k)/2$ minus the corresponding half-integer, again transverse. Locally the target is a smooth curve given by its null angle and fixed momentum sign. Equivalently one may use the normalized phase minus the phase of this curve at the same final level, since the curve is a graph there. The second reversal gives period $n$.
* A normal-to-normal branch for even $n$ persists by the same shooting argument, starting at $P=0$ and imposing $P=0$ at step $n/2$. For coprime $m,n$ the reference orbit is regular, so its continuation remains regular.

Thus whenever the simple-zero test applies, a zero belonging to one of these singular cycles cannot yield an additional regular solution. The branch and all its iterates are already accounted for.

## 5. All odd periods up to the prescribed bound

Choose $g_0(\phi)=\cos 2\phi$. In phase time on an upper resonant component,
$$
 g_0(\phi(s))=-2\kappa\,\operatorname{sn}(s,\kappa)\operatorname{dn}(s,\kappa)
 =2\kappa\,\partial_s\operatorname{cn}(s,\kappa).
$$
Suppose the reduced denominator $p$ of $m/n$ is odd, as it necessarily is for odd $n$. The sum of $\operatorname{cn}$ over this orbit is a positive constant times
$$
 \operatorname{cn}(4pK_*z,\kappa_*),
$$
where the new elliptic nome is $q^p$, with
$$
 q=\exp(-\pi K'/K),\qquad K'=K(\sqrt{1-\kappa^2}),\qquad K_*=K(\kappa_*).
$$
Indeed the [Fourier series for cn](https://dlmf.nist.gov/22.11.E2) has odd harmonics $j$ in $z$ with coefficients proportional to $q^{j/2}/(1+q^j)$. Summation keeps precisely odd multiples of $p$, with the same coefficients up to a common factor after replacing $q$ by $q^p$. Repetitions multiply the result. The [nome](https://dlmf.nist.gov/22.2.E1) increases strictly from zero to one with the modulus, by monotonicity of the two elliptic integrals.

Here $q^p<e^{-\pi}$ and hence $\kappa_*^2<1/2$. In fact $ps_0/K=p(1-2m/n)$ is a positive integer and $s_0<K'$. The latter inequality is immediate if $\kappa^2\le1/2$ because $s_0<K$. Otherwise enlarge the upper limit in $s_0$ to $\pi/4$ and substitute $\sin t=\sin w/\sqrt2$. On squaring the integrands the desired comparison with $K'$ is
$$
 (1-X)(1-(1-\kappa^2)X)<(2\kappa^2-X)(1-X/2),
 \qquad X=\sin^2 w.
$$
The difference is $(2\kappa^2-1)(1-X+X^2/2)>0$.

By (4) the relevant function is proportional to the second derivative of the new $\operatorname{cn}$. The [Jacobi differential equation](https://dlmf.nist.gov/22.13.E14) gives
$$
 \operatorname{cn}''=(2\kappa_*^2-1)\operatorname{cn}-2\kappa_*^2\operatorname{cn}^3.
$$
Its only zeros are the simple zeros of $\operatorname{cn}$, namely $pz=1/4,3/4$ modulo one. Simplicity follows also from the nonzero phase acceleration at the turning points. These are precisely the two cycles of formal edges. Indeed multiplying $z_c$ by the odd $p$ gives the two quarter phases up to exchange. Section 4 gives their continued singular branches, including when $n$ repeats a primitive odd period.

Thus no regular orbit of an odd period from 3 to $N$ exists for sufficiently small nonzero $\epsilon$. Otherwise a sequence would limit to one of the finitely many levels in §1 and contradict local uniqueness at the simple zeros. The same explicit function $f=(\sin 2\phi-b)\cos2\phi$ works for this whole finite list.

## 6. Simultaneous sharpness

Keep the same tall ellipse and now take
$$
 g_0(\phi)=\cos 2\phi+\lambda\sin 2\phi,\qquad
 f(\phi)=(\sin 2\phi-b)\,g_0(\phi).
$$
Here $\lambda$ is small and nonzero. Consider any resonance $\alpha=m/n$ with $3\le n\le N$. Again let $p$ be its reduced denominator and set $j_0=p/\gcd(p,2)$.

The added term uses
$$
 \sin2\phi(s)=1-2\kappa^2\operatorname{sn}^2(s,\kappa).
$$
The [Fourier series for the square of sn](https://dlmf.nist.gov/22.11.E13) has frequencies $2j$ in $z$ with nonconstant coefficients proportional to $j q^j/(1-q^{2j})$ for $j=1,2,\ldots$. The orbit sum keeps exactly the multiples of $j_0$ in this index. Consequently it is a constant plus a nonzero multiple of
$$
 \operatorname{sn}^2(4K_\dagger j_0 z,\kappa_\dagger),\qquad
 K_\dagger=K(\kappa_\dagger),
$$
where the new nome is $q^{j_0}$. Its derivative has simple zeros precisely at $4j_0 z\in\mathbb Z$. Indeed $\operatorname{sn}$ and $\operatorname{cn}$ have disjoint simple real zeros at even and odd multiples of the quarter period respectively, while $\operatorname{dn}$ never vanishes there. These properties also follow from the elliptic phase parametrization.

For **odd $p$**, the added derivative vanishes at every simple zero from §5. For sufficiently small $|\lambda|$ these remain the only zeros, still simple. To see this, use disjoint intervals about the zeros where the original derivative of the drift has fixed nonzero sign, and a positive lower bound for the absolute original drift on the rest. The argument in §5 uses the reduced denominator and hence also applies if $n$ repeats an odd period.

For **even $p$**, the sum of the $\cos2\phi$ term is identically zero by its odd harmonics. The added derivative therefore determines all zeros of (4), each simple. They form two cycles, $pz=0$ and $pz=1/2$ modulo one. The normal phases lie in one cycle and the formal phases in the other, since the reduced numerator is odd. Section 4 with period $p$ gives one regular normal orbit and one singular cycle. Section 3 applied to the full $n$ shows that these smaller-period branches and their iterates exhaust the nearby solutions even if $p<n$. The same observation applies to the two singular cycles for odd $p$. No new primitive orbits arise by repetition.

There are only finitely many levels. Choose one nonzero $\lambda$ small enough for all of them and then one sufficiently small nonzero $\epsilon$. By §1 and the local uniqueness at each simple zero, every primitive regular upper orbit of period $3\le n\le N$ on this table comes from a reduced even resonance with denominator exactly $n$. There is exactly one geometric orbit at each such upper resonance. Its $n$ starting states are the iterates of one normal orbit, and reversal adds no orbit. The lower copies are obtained by central symmetry.

This gives a single smooth, positively curved example with exactly $\varphi(n)$ primitive spacelike orbits for each even $n$ in the range and none for odd $n$. In particular both the total and the per-word lower bounds from [continuation](continuation.md) are sharp. The table can depend on $N$.

## 7. A single oval excluding odd periods of both causal types

For just the odd exclusion, the unperturbed **circle** $b=0$ suffices. Take $f(\phi)=\sin 2\phi\cos 2\phi$ from §5. We explain why the height assumption in §1 can be dropped here.

A zero limiting level is excluded as before by the separated turns. An infinite limiting level would require strict alternation of the dominant term all the way around an odd cycle, impossible. At a finite positive level $k>1$ the circle map exchanges the two momentum signs every step. At $k=1$ the same holds off the two zero-momentum states by continuity and invertibility. Those two states form the diameter, so they cannot occur in an odd cycle either. Thus every relevant limiting cycle is on an upper or lower component $0<k<1$. Sections 2–5 apply unchanged.

The coordinate swap $(x,y)\mapsto(y,x)$ fixes $u$ and negates $v$. On the circle parametrized as $(u,v)=(\sin\phi,-\cos\phi)$ this sends $\phi$ to $\pi-\phi$ and negates $f$. Hence it exchanges the two perturbed tables at $\epsilon$ and $-\epsilon$, as well as exchanging spacelike and timelike trajectories. Both signs exclude the odd spacelike periods when $0<|\epsilon|$ is sufficiently small. Each such table therefore excludes every odd period up to $N$ for both causal types simultaneously.
