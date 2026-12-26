# A reference ellipse and its rotation coordinate

The [ellipse results of Adabrah, Dragović and Radnović](https://arxiv.org/pdf/1906.04911#page=5) give algebraic tests for periodicity. Here we derive the real phase coordinate, including the singular phases, to support a deformation argument.

## Momentum

Let $\gamma(\phi)=(u(\phi),v(\phi))$ run counterclockwise in the null-coordinate plane. For a chord from $\phi$ to $\psi$ put $w=\gamma(\psi)-\gamma(\phi)$, $D=\sqrt{w_u w_v}$. The momentum evaluated with tangent $t=\gamma'$ at either end and the associated quantity $J$ are
$$
 P=\frac{t_u w_v+t_v w_u}{2D},\qquad
 J=2P^2-2t_ut_v=\frac{\det(t,w)^2}{2D^2}.
$$
Both are preserved across the reflection at a vertex. Spatially separated endpoints need not have the same $J$ on a general oval. For the oriented chord,
$$
 dD=P_\psi\,d\psi-P_\phi\,d\phi .
$$
The reversal involution in these coordinates is $I(\phi,P)=(\phi,-P)$.

## The ellipse

Use a physical ellipse of vertical-to-horizontal ratio $a\ge1$,
$$
 (x,y)=\frac{(\sin\phi-\cos\phi,\ a(\sin\phi+\cos\phi))}{\sqrt{2(1+a^2)}} ,
 \qquad b=\frac{a^2-1}{a^2+1},\qquad d=\sqrt{1-b^2}.
$$
In the null-coordinate plane it has $\det(\gamma,\gamma')=d$ and $2u'v'=\sin 2\phi-b$. Write $h=(\psi-\phi)/2$. The chord satisfies
$$
 D^2=2\sin^2 h\,(\sin(\phi+\psi)-b),\qquad
 \det(\gamma'(\phi),w)=-\det(\gamma'(\psi),w)=2d\sin^2 h .
$$
Thus the same $k=J/d^2>0$ applies throughout the orbit, and
$$
 G=1-\cos(\phi-\psi)-2k(\sin(\phi+\psi)-b)=0,\qquad
 P_\phi=\frac{G_\psi}{2\sqrt{2k}},\qquad
 P_\psi=-\frac{G_\phi}{2\sqrt{2k}}. \tag{1}
$$
The last two equalities follow by substitution into the momentum formula. Labels on $P$ denote the endpoints and those on $G$ are partial derivatives at fixed $k$.

For each $\phi$ the first equation is a sinusoid in $\psi$ plus a constant. The value of $G_\psi$ selects the root uniquely, smoothly even at coalescing roots when the pair of equations is used. Indeed the sinusoid has prescribed nonzero value $1+2kb$ and prescribed derivative. The circle identity for this pair is
$$
 P^2=(d^2 k+\sin 2\phi-b)/2 . \tag{2}
$$
The inverse is obtained by reversing. Equations (1) also allow $\psi=\phi$ when $\sin 2\phi=b$. This is a formal edge of zero length and reverses the sign of $P$. It cannot occur in a genuine billiard path. Conversely, an impact at a lightlike tangent in this extension has a formal zero edge either before or after it, as seen by taking the two signs of $P$.

On each regular level (2) the map commutes with the flow
$$
 \dot\phi=P,\qquad \dot P=\tfrac12\cos 2\phi.
$$
Indeed $G_\phi P_\phi+G_\psi P_\psi=0$. Differentiation along the level gives $\dot\psi=P_\psi$ where $G_\psi\ne0$, then the momentum equation follows from (2) and continuity. This also covers regular turning points of the phase flow, where $\cos 2\phi\ne0$.

## Upper and lower components

For $0<k<1/(1-b)$ there is one component above $y=0$ and its centrally opposite copy below. Define
$$
 \kappa^2=\frac{1-b+d^2 k}{2},\qquad
 \beta=\tfrac12\arccos b,\qquad
 K=K(\kappa)=\int_0^{\pi/2}\frac{dt}{\sqrt{1-\kappa^2\sin^2t}} .
$$
On the upper component write $\theta=\phi-\pi/4$. The level satisfies $P^2=\kappa^2-\sin^2\theta$, so the flow time $s$ from $\theta=0,P=\kappa$ is periodic modulo $4K$ with
$$
 \sin\theta=\kappa\,\operatorname{sn}(s,\kappa),\qquad
 P=\kappa\,\operatorname{cn}(s,\kappa).
$$
These are the standard Jacobi functions obtained by inverting the elliptic integral. The lightlike endpoints of $T$ are $\theta=\pm\beta$. Write
$$
 s_0=\int_0^\beta\frac{dt}{\sqrt{\kappa^2-\sin^2 t}} .
$$
At the right lightlike point the formal edge goes from $s_0$ to $2K-s_0$ since $G_\psi=-2k\cos 2\phi$ there is positive. The map thus preserves this component and translates every phase by
$$
 \Delta=2(K-s_0),\qquad \alpha=\frac{\Delta}{4K}=\frac12-\frac{s_0}{2K}. \tag{3}
$$
The other component follows by central symmetry. The rotation $\alpha$ increases from zero to $1/2$ with strictly positive derivative. Indeed $K$ increases and $s_0$ strictly decreases as $\kappa$ increases, with $s_0=K$ in the lower limit and $K\to\infty$ at the upper one.

In phase time the $L$ interval has centre $-K$ and length $\Delta$, and $R$ has centre $K$ and length $\Delta$. The rest is $T$ apart from the four cuts. For phases avoiding the cuts, a rational $\alpha=m/n$ in lowest terms gives primitive period $n$ and exactly $m$ visits each to $L,R$. For $n$ even, $m$ odd, all cuts are congruent modulo $4K/n$. All regular phases therefore give the same cyclic word, obtained for example by starting at $-K$. This is the word in the [statement](README.md). Starting at $-K$ gives the unique normal launch at $L$ for this upper resonance and after $n/2$ steps reaches $K$.

## Why a tall ellipse suffices to exclude other words

Choose $a$ so large that points of $T$ have height more than $n$ horizontal widths above zero, and similarly for $B$ below. This is possible since $\theta\in[-\beta,\beta]$ on the closed upper arc and $\beta\to0$. A spacelike chord changes height by at most one width. By the [all-turn observation](geometry.md), a primitive orbit with $n\ge3$ has a visit to $T$ or $B$ and lies strictly on that side. The same separation holds under small smooth perturbations, with a positive margin.

The remaining ellipse levels cannot give any such orbit. If $k>1/(1-b)$ the two sheets in (2) have nonzero momentum throughout. The map exchanges them, by continuity from a formal edge on each sheet. Its square is a translation in the flow time on each circle. An open half of the ellipse in $\phi$ has exactly half the time circumference by $\pi$-periodicity of the speed. A finite orbit of a nonidentity translation cannot fit inside an open semicircle, since its distinct points are equally spaced. An identity translation gives only period at most two. At equality $k=1/(1-b)$ the zero momenta are on the horizontal diameter. Off these two points the upper half has two open sheets with infinite time to either end. The map still exchanges signs by continuity. If a trajectory stays above zero, the square returns to the same open sheet and is a translation there, by commutation with the flow. A periodic point would again have period at most two. These arguments also apply to formal edges. In fact no such cycle of length at most two is possible strictly above zero on these levels. A cycle using a zero edge would require two successive zero edges at the same point, contrary to the prescribed starting momentum sign. Traversing a nonzero edge back and forth requires zero momentum at both vertices. On the levels considered here this occurs only at the horizontal diameter. The [perturbation proof](perturbation.md) deals separately with $J$ tending to infinity on nearby tables.
