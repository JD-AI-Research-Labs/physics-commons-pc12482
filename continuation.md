# Continuing each even word

Fix $n=2r$, $0<m<r$, $\gcd(m,n)=1$ and the upper word in the [statement](README.md). The lower case follows by reflection. We first assume positive curvature only at the four lightlike tangencies.

## Shooting from a normal

Deform the circle into the desired table. One explicit path uses the unit level of the convex combination of their gauges about a common interior point after translation. Each gauge is the positive homogeneous function of degree one taking value one on its boundary. It is smooth off the centre, with positive radial derivative, and the circle term gives positive curvature until the final table. This is a compact smooth family of regular curves.

Use normalized arclength along $L$ increasing from 0 to 1 between the two lightlike points, parametrizing the boundary counterclockwise in $(u,v)$ throughout. From a point of $L$ send the unique inward normal ray, with initial momentum $P_0=0$ in [null coordinates](ellipse.md). On the relatively open set of launches and deformation parameters where the first $r$ hits are regular and have the prescribed first half of the word including $R$ at step $r$, record the scalar $P_r$. It is continuous by transverse intersection and reflection. A zero gives a trajectory that retraces the first half, hence the full word. This word is a palindrome about both normal impacts by its construction on the phase circle. A shorter period is impossible since a repetition count would divide both $m$ and $n$.

At the circle there is exactly one zero. The upper and lower components in the [phase calculation](ellipse.md) cover normal launches except the diameter, by (2). The number of $L$ turns determines the resonance. The normal start on the upper component has phase $-K$. The zero is simple. On the open upper part of $L$ the level parameter at a normal start is strictly monotone with nonzero derivative by (2). In the normalized phase $s/(4K)$ the start is fixed, the endpoint after $r$ steps has derivative $r\alpha'(k)>0$ with respect to the level, and the momentum has simple zeros at the two phase extrema. Those extrema stay at fixed normalized phases as the level varies.

## What a collision can do

We show that this zero set stays compact inside the allowed launches, including both endpoint tables of the deformation. Take a convergent subsequence of the closed $n$-tuples of vertices and of the deformation parameter. A chord with distinct limiting endpoints has nonzero limiting tangent determinant at each end by strict convexity. A shrinking chord at a non-null tangent has $J\to0$ at both ends by the formula in [the reference calculation](ellipse.md). A shrinking chord at a lightlike tangent has comparable absolute determinants at its two ends, both of order the squared parameter separation, by positive curvature there.

At the normal start $J_0=-2u'v'$ is bounded. The preceding facts propagate boundedness from each end to the next, ruling out macroscopic lightlike edges. They also propagate a zero limit in either direction. A zero limit would force every edge to shrink, impossible since the closed $L$ and $R$ arcs are disjoint. Thus all the $J$'s stay bounded above and away from zero. In particular both normal impacts remain interior.

At a shrinking edge let $\delta$ be its parameter separation. One component of its chord has magnitude comparable to $\delta$ and the other is $O(\delta^3)$ since $D^2=O(\delta^4)$. Near a horizontal lightlike tangent use $u$ as local coordinate, centred at the varying tangency. The graph $v=f(u)$ has $f'(0)=0$ and $|f''|$ bounded away from zero. The secant slope is $O(\delta^2)$. Taylor expansion about the midpoint shows the endpoints straddle the tangency, with midpoint $O(\delta^2)$ from it. In particular the ratio of the absolute determinants tends to one. The two endpoint momenta of this edge have opposite limits. Indeed in $2DP=u'\Delta v+v'\Delta u$ the second term dominates and changes sign, while $J$ has the same limit and $u'v'$ vanishes. The vertical case exchanges coordinates.

Consequently any limiting double hit reverses the momentum. At a null point a nonzero limiting momentum uniquely determines a forward step in the following extended sense. For a horizontal tangent a nonzero spacelike outgoing chord has $\det(\gamma',w)>0$, so $P>0$. For a shrinking outgoing chord the dominant term just computed gives $P<0$. For a vertical tangent these signs are exchanged. In the nonzero case the unit direction is unique since the momentum specifies one velocity component and the product of the components is one. The next intersection is then unique. In the zero-edge case the next state is exactly $(\phi,-P)$. The reverse rule follows by negating momenta. At a nonsingular point uniqueness is ordinary billiard reflection.

A lightlike impact cannot have two nonzero adjacent chords, by the opposite signs for incoming and outgoing momenta there. Hence the only possible obstruction is an edge of zero length. Let $z_j$ denote the limiting states and $I$ momentum reversal. If $z_{j+1}=I z_j$, uniqueness and reversal give
$$
 z_{2j+1-i}=I z_i
$$
throughout the periodic path. Since $I z_0=z_0$, the sequence would have an odd period $2j+1$. Its least period would then divide $r$ as it divides $2r$, which gives $z_r=z_0$. This contradicts the opposite normal impacts on $R$ and $L$. Thus the limit is a regular solution with the prescribed word.

## Parity

For clarity, parity here is the one-dimensional sign degree. At any fixed table enclose its compact set of zeros inside finitely many disjoint closed intervals of admissible launches with nonzero endpoint values. Count modulo two the intervals with opposite endpoint signs. The count is unchanged by subdivision at nonzeros or by changing this cover, by a common refinement. The same intervals work for nearby tables by openness and compactness of the entire zero set. Otherwise uncovered zeros would have an uncovered limit. Hence parity is constant along the deformation. It was one at the circle, so at least one regular orbit survives.

## Finite-order flatness

The conclusion extends if a lightlike support has contact of any finite even order $p\ge2$. Here is the limiting argument since a comparison of curvatures at the endpoint alone would be insufficient.

In suitable null graph coordinates, centred at the lightlike point with the body above the graph, write
$$
 f(t)=c t^p+O(|t|^{p+1}),\qquad c>0 .
$$
Approximate it by $f_\eta(t)=f(t)+\eta t^2$ near zero, using a fixed smooth cutoff farther out. On the annulus where the cutoff changes, $f''$ is strictly positive by the expansion and smoothness, so small $\eta>0$ preserves convexity. Do this in disjoint neighborhoods of the affected tangencies. The resulting smooth closed ovals have the same four null points and positive curvature there. Apply the result already proved and take a sequence $\eta\to0$.

For a shrinking edge near such a point put $\rho=\max(|t_1|,|t_2|)$, $l=|t_2-t_1|$, $H=\eta+\rho^{p-2}$. The absolute determinants with graph tangents at each end are comparable to $Hl^2$. Indeed each is an integral of $f_\eta''$ with weight equal to distance from one endpoint. The upper bound is immediate and a fixed fraction of the interval next to its larger absolute endpoint has $|t|\ge\rho/2$, giving the lower bound. Parameter changes multiply by bounded positive speed factors in absolute value. Choose parametrizations converging smoothly, for instance by normalized boundary arclength. Thus the boundedness and positive lower bound for $J$ propagate just as before.

The secant slope is now $O(H^2 l^2)=o(H\rho)$. The endpoints must be on opposite sides since on the same side the absolute slope is at least a constant times $H\rho$, by integrating $|f_\eta'|$ on the same fixed fraction. Moreover $|t_1|/|t_2|\to1$. To see this, rescale $t=\rho z$ and divide the graph by $H\rho^2$. Every subsequential limiting graph is a convex combination of $z^2$ and $cz^p$ and the rescaled endpoint heights agree. One absolute endpoint equals one, so the other must as well. The rescaled derivatives converge too, hence have opposite equal-magnitude limits at the two ends. This proves determinant ratio one and momentum reversal as above. The same contradiction at the two normals excludes singular limits.

This final estimate uses finite contact order. A support of infinite order can have quite different rates of flattening on its two sides.
