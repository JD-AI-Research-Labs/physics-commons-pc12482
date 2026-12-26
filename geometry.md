# Geometry and the case of one turn on each side

## Coordinates and normality

Write $u=x+y$, $v=x-y$. A spacelike chord has $D^2=\Delta u\,\Delta v>0$ and length $D>0$. The cone increasing in both coordinates is the rightward cone. Its negative is the leftward cone. In the $(u,v)$ diagram the arcs $L,T,R,B$ occupy the southwest, southeast, northeast and northwest sides, respectively. In particular $T$ runs from the minimum $A$ of $v$ to the maximum $C$ of $u$, increasing in both coordinates. $L$ ends at $A$ and $R$ starts at $C$.

At any regular vertex stationarity of the sum of neighboring lengths says exactly that the two unit velocities have equal tangential momentum. Their normal components must have opposite signs by strict convexity. The metric normal is non-null, so equal norms then give reflection. Stationarity in a free endpoint means incidence along the metric normal. Conversely these reflection conditions imply stationarity. A timelike tangent reverses the horizontal direction of spacelike motion, and a spacelike tangent preserves it. This follows by reducing the tangent to a coordinate axis in an orthonormal Lorentz frame. The supporting line determines the sense of each reversal, from leftward to rightward on $L$, and the reverse on $R$. Thus the two kinds of turn alternate.

A periodic path with only turns is the unique spacelike diameter, possibly repeated. To see the uniqueness needed here, maximize the sum of lengths on a prescribed alternating cycle of points in the closed convex body, with every $L$-to-$R$ difference in the closed rightward cone. This is a concave objective on a convex set by concavity of the geometric mean. Any actual all-turn orbit is a global maximizer. In fact its length gradient in each coordinate is a nonzero outward supporting covector. At an $L$ vertex both components of the gradient are negative and at an $R$ vertex both are positive. Stationarity and the indicated arcs give the support claim. Strict convexity gives strict inequality against any distinct tuple by that supporting functional. Shifting the tuple by two positions shows it has period two. The term diameter here means a doubly normal chord. Such a chord exists by maximizing $D$ over ordered body pairs in the closed rightward cone. The maximum is positive and its supporting covectors put the two endpoints on $L,R$.

## The endpoint construction

Fix $n=2r\ge4$. For each $q\in T$ maximize $D(p,q)$ over body points $p$ with $p\le q$ coordinatewise. Call the value $l(q)$. Maximize $D(q,p)$ over $p\ge q$ for $h(q)$. Both values are positive since $A<q<C$ coordinatewise. The maximizing points lie in the open arcs $L,R$ respectively. Indeed the nonzero gradient has two strictly negative or two strictly positive entries, and at a maximum it supports the body. Strict convexity gives uniqueness. Both functions extend continuously to the endpoints. At $A$ the first feasible set shrinks to $A$, and at $C$ the second shrinks to $C$. At every positive value the strict inequalities at its maximizer give lower semicontinuity, and compactness gives upper semicontinuity everywhere. On the open arc the ordinary derivative equals the partial derivative at the unique maximizing point, by bounding the change with the old and new optimizers. The same argument applies from one side at a positive endpoint value.

Minimize over $A\le q_1\le\cdots\le q_{r-1}\le C$ on the closed arc the continuous function
$$
 l(q_1)+\sum_{j=1}^{r-2} D(q_j,q_{j+1})+h(q_{r-1}).
$$
Allow zero distances here only in the compact minimization.

No point in a minimizing tuple can be $A$. Move the last such point by arclength $\delta$ towards $C$. Its next contribution decreases to first order since the tangent at $A$ points along positive $u$ and the next chord is strictly rightward. If there is no next point the same holds for $h$. Its preceding contribution is $o(\delta)$. For a preceding copy of $A$ this follows from $\Delta u=O(\delta)$, $\Delta v=o(\delta)$. For $l$ a little care is necessary at flat points, as the maximizing point on $L$ can move more than $\delta$ in $u$.

Write the local lower boundary as $v=v_A+f(u-u_A)$, where $f(0)=f'(0)=0$. With $a=u(q)-u_A=O(\delta)>0$, any eligible $p$ has $v(p)-v_A\in[0,f(a)]$. The farthest permitted left offset $b$ satisfies $f(-b)=f(a)$ and $b\to0$. Smoothness gives $f(a)=O(a^2)$. Hence
$$
 l(q)^2\le (a+b)f(a)=o(a^2).
$$
This suffices without a curvature lower bound. At $C$ the reversed argument excludes its first occurrence.

An adjacent repetition in the open arc is impossible. Delete one copy and insert a point strictly between two distinct consecutive survivors if there are two. The reverse triangle inequality is strict on three distinct ordered boundary points by strict convexity. If there is just one distinct survivor $q$, prepend an interior $q'<q$. With $p$ the optimizer for $l(q')$,
$$
 l(q')+D(q',q)<D(p,q)\le l(q).
$$
Zero repetitions elsewhere do not change this argument.

The minimizer is therefore interior. Differentiating gives all intermediate reflections and the endpoint optimizers give normal reflections. Follow the path back along itself. It has $n$ impacts and is primitive since it visits $L$ only once. Repeating the construction on the other side gives the $B$ word. The proof uses no positive-curvature hypothesis. The [ellipse analysis](ellipse.md) gives the remaining candidate words.
