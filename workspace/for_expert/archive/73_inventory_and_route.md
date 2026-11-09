# Inventory, current state, and a request for the route to \(q1\)

This report takes stock of what is usable after the recent retractions, states the current frontier, and asks for a concrete route to \(q1\), including directions the project may have overlooked.

## Part I. The problem

For fixed \(A,C,L_0\), find \(L=[L_0;R]\) with
\[
(5a)\ \operatorname{rank}[LA;L;CA;C]=\operatorname{rank}[L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda L-LA;CA;C]=\operatorname{rank}[L;CA;C]\ \forall\lambda.
\]
The literature (Fernando, 2026) has settled the characterization, existence, order spectrum, per-order conditions and the minimum order. The only open question is the complexity of the existential condition \(\exists\Theta\), i.e. \(q1\).

## Part II. What is usable

- \(\mathrm{DEC}(q)\in\exists\mathbb R\) via the direct pencil certificate; this is the current upper bound.
- The block criterion: with \(Z:W=\operatorname{im}H\to\mathbb C^q\), the pencil is bad iff some eigenvector of \(A_W\) is killed by \(B_\perp\); equivalently \(\ker(A_*-\lambda I)\cap\ker B_*=\{0\}\) for all \(\lambda\).
- The closedness/generic-gcd machinery for the bad locus, and the gcd criterion for a fixed candidate.
- Low-\(c\) classification: \(c=0\) impossible; \(c=1\) with \(W_L\subseteq D\) infeasible (hyperplane lemma and eigenlines), \(c=1\) with \(W_L\not\subseteq D\) admissibility vacuous but the pencil can be bad; \(c=2\) forced-plane row-wise criterion, and the two test instances infeasible for all \(q\) under \(\mathsf P_{\mathrm{ind}}\).
- A four-layer exact solver (geometry, compressed rows, lifts, spectral gcd).
- Component bounds: invariant part via cyclic vectors, non-invariant part via the \(B_{u,v}\) Bezout bound.
- Rigidity: \(A(K_0)\subseteq K_0\) and \(\omega>0\) implies infeasibility; the local version only gives \(A(V)\subseteq V\) (seed 10 is a counterexample to the stronger claim).
- A \(10\)-dimensional family with fixed \(A,C,L_0\), variable kernel and \((5a)(5b)\) for all \(t\); this retracts the old "\(\omega=2,q=3\) impossible" claim.
- A uniform spectral lemma: a shift filtration gives a fixed unit minor \((-1)^\omega\) in \((\lambda I-D)|_W\), hence constant pencil rank for all parameters.
- The full \(q=2\) structure: with \(S=\operatorname{row}[L_0;CA;C]\), \(Q=(\mathbb C^n)^*/S\), \(u=[L_0A]\), \(x=[l]\), \(v=[lA]\), one has \(u,v\in\operatorname{span}\{x\}\). If \(u\ne0\), this is **linear** (it forces \(x\propto u\)). If \(u=0\), it is the quadratic condition \(\det[S;l;lA]=0\).

## Part III. What is retracted

- The "\(\omega=2,q=3\) impossible" claim (217): retracted by the \(10\)-dimensional family.
- The reduced determinant gate \(\det M=ad-bc\) (234/237): it omits the row \(L_0A\). With the full \((5a)\), that instance satisfies \((5a)\iff b=0,d=0,c\ne0\), and then \((5b)\) always fails (\(\Delta=c(\lambda^2-\lambda-1)\)). The instance has no feasible \(L\); the boundary witness \((0,0,1,1,0)\) is not feasible.
- The no-drop obstruction (233) is **not** refuted by 234; after the retraction it is again an open conjecture.

## Part IV. Where the multiplication gate stands

A sound gate would need a map from observer witnesses to \((x,y,z)\) with \(z=xy\), and back. The full \(q=2\) analysis shows:

- \(u\ne0\) gives only linear conditions, so it cannot encode multiplication;
- \(u=0\) gives a homogeneous quadratic form \(D(l)=\det[S;l;lA]\). In a normalized chart, \(D=0\) could become \(z=xy\).

We found an explicit \(u=0\) instance with \(S\) of rank \(3\) and \(D\) of quadratic rank \(3\). A rank-\(3\) form is not enough: \(z-xy\) needs a rank-\(4\) hyperbolic part plus a linear term (in a chart). The concrete target is therefore a \(u=0\) instance with \(D\) of rank \(4\), then a linear change of variables to \(xy+zw\), then \(w=1\) to get \(z=xy\), with the chart boundary and \((5b)\) guard handled separately.

## Part V. Questions

**Question 1 (route).** Given the inventory above, which route to \(q1\) is most promising:
(a) hardness via the \(u=0\), rank-\(4\) gate and circuit composition;
(b) hardness via a different target problem (static output feedback, affine rank minimization, arithmetic circuits);
(c) tractability/parameterized algorithms for fixed \(c\);
(d) a structural paper first, with \(q1\) left open?

**Question 2 (rank-4 gate).** Is the \(u=0\), rank-\(4\) determinant target worth pursuing, or is there a known obstruction (chart boundary, the \(L_0A\) condition, or the fact that \((5a)\) is homogeneous while the gate is affine)? If it is worth pursuing, what is the cleanest way to construct rank \(4\) and to handle the normalization boundary?

**Question 3 (overlooked directions).** Are there directions the project has ignored? For example:
- descriptive complexity: is the observer condition known to be complete for a class smaller than \(\exists\mathbb R\) (generic rank, linear matroid, \(\mathrm{NP}\cap\exists\mathbb R\))?
- algebraic algorithms: determinantal ideals on Grassmannians, symbolic elimination, real root counting for fixed \(c\);
- real versus complex: the project works over \(\mathbb C\); does the original problem over \(\mathbb R\) change the complexity?
- the convention \(\mathsf P_{\mathrm{ind}}\) versus \(\mathsf P_{\mathrm{full}}\);
- using the known \(\exists\mathbb R\)-complete target problems directly (static output feedback 2026, affine rank minimization at rank 3).

**Question 4 (paper).** Should the structural results (low-\(c\) classification, rigidity, \(\exists\mathbb R\) upper bound, uniform spectral lemma, and the negative gate results) be consolidated into a paper now, or is that premature?

**Question 5 (judgement).** What is your current best guess for \(q1\): hard (\(\exists\mathbb R\)-complete or NP-hard), tractable (polynomial), or intermediate/parameterized? Which single experiment or theorem would most efficiently discriminate between these?
