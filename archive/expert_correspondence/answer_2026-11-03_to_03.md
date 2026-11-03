# Review of `03_minimum_order_gap_and_conjecture.md`

The report makes a useful advance: it has separated the algebraic minimum \\(q_0\\) from the spectral feasibility problem, corrected the greedy-closure argument, and identified a sharp-looking conjecture about what can happen at \\(q_0\\).

My overall assessment is:

1. The proved rank obstruction is sound and useful. It gives an exact necessary condition for spectral feasibility, and it correctly rules out the earlier overstrong Type II claim.
2. Conjecture T is plausible, but the present evidence does not establish it. More importantly, the proposed route from a spectral obstruction to a smaller algebraic augmentation is not automatic. It needs a genuinely new construction.
3. The factorisation \\((\star)\\) is a clean exact reformulation, but its geometric interpretation should be stated more precisely: it is about eigenspaces of \\(\Lambda\\) embedded in the first block of the row-coordinate space, not simply about the spectrum of \\(\Lambda\\) “avoiding” \\(\operatorname{im}H\\).
4. For computation, I would not start with full resultants. The most promising low-overhead route is to parameterise the admissible nullspaces on Grassmann charts, impose the algebraic condition using rank/minor equations, and then test spectral feasibility using the pencil criterion or a bounded-degree Toeplitz matrix.
5. The priority should be to try to falsify T before investing heavily in a proof. In particular, search systematically for Type III examples with \\(h\<q_0+r_1\\) but \\(d\_{\rm fin}>0\\).

I will go through the questions and then give a concrete next-stage plan.&#x20;

## Q1. Is Conjecture T supported by the literature?

The literature supports the framework around T, but I have not found a published theorem that implies T itself.

The most directly relevant reference is Tyrone Fernando, A Minimum-Order Functional Observer Beyond the Darouach and Luenberger Constructions (arXiv:2609.33615, September 2026). It establishes that:

- \\(q_0=\sum_j\eta_j\\) is the minimum order allowed by the algebraic condition;
- the minimum-order algebraically admissible augmentation need not be unique;
- \\(q\_{\min}=q_0\\) precisely when at least one member of the complete minimum-order algebraic family also satisfies the spectral condition.&#x20;

  [image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

  arXiv+1



The paper then gives an explicit finite spectral test for each member of that family: the relevant maximal minors must have gcd equal to one.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arXiv



That is important because it gives a precise formulation of the \\(q_0\\) problem. But it does not, as far as I can establish from the paper, replace the spectral test by your proposed rank threshold

\\[ h\<q_0+r_1. \\]

In particular, the literature gives a necessary-and-sufficient test for the existence of a spectrally feasible member of the \\(q_0\\) family, but not the stronger simplification asserted by T.

### What your evidence establishes

Your necessary condition is

\\[ q+r_1-s\le h\<q+r_1. \\]

For a full-row-rank minimum-order augmentation, \\(s=q_0\\), so this becomes

\\[ h\ge r_1,\qquad h\<q_0+r_1. \\]

The first inequality is automatic in many settings, but the second is the significant obstruction. Your 698-pencil check is useful validation of the necessary condition, not evidence of sufficiency by itself.&#x20;

03_minimum_order_gap_and_conjecture.md



T is therefore a natural strengthening:

\\[ \boxed{ q=q_0,\quad (5a),\quad h\<q_0+r_1 \quad\Longrightarrow\quad (5b). } \\]

I would retain it as a conjecture, not as a literature-supported fact.

One qualification about the reported \\(39/56\\) result: the 39 successful cases are genuine witnesses for \\(q\_{\min}=q_0\\). But the 16 cases with no sampled witness do not establish \\(q\_{\min}>q_0\\); they establish only that the search did not find a witness. Your report correctly distinguishes these outcomes.&#x20;

03_minimum_order_gap_and_conjecture.md



## Q2. Is the factorisation \\((\star)\\) a useful or known formulation?

Yes. It is a clean and exact reformulation. I would, however, sharpen its geometric interpretation.

You have

\\[ Q\_{\mathcal L}(\lambda)=D(\lambda)H, \\]

where

\\[ H=\begin{bmatrix}\mathcal L\\\CA\\\C\end{bmatrix}, \qquad D(\lambda)= \begin{pmatrix} \lambda I-\Lambda&-G_1&-G_0\\\ 0&I&0\\\ 0&0&I \end{pmatrix}. \\]

The kernel is particularly simple:

\\[ \ker D(\lambda) = \left\\{ \begin{pmatrix}v\\\0\\\0\end{pmatrix}: (\lambda I-\Lambda)v=0 \right\\}. \\]

Thus, writing

\\[ Jv=\begin{pmatrix}v\\\0\\\0\end{pmatrix}, \\]

we obtain

\\[ \ker D(\lambda)=J\ker(\lambda I-\Lambda). \\]

Since \\(\dim\operatorname{im}H=h\\),

\\[ \operatorname{rank}(DH) =h-\dim\bigl(\operatorname{im}H\cap\ker D(\lambda)\bigr). \\]

Consequently,

\\[ \boxed{ (5b)\iff \operatorname{im}H\cap J\ker(\lambda I-\Lambda)=\\{0\\} \quad\text{for every }\lambda\in\mathbb C. } \\]

This is a more precise statement than saying that “the spectrum of \\(\Lambda\\) must avoid \\(\operatorname{im}H\\).” The spectrum consists of scalars, whereas \\(\operatorname{im}H\\) is a subspace. What must be avoided is the embedded eigenspace \\(J\ker(\lambda I-\Lambda)\\).

There is a useful interpretation:

- \\(\Lambda\\) determines the possible eigen-directions in the first block.
- \\(H\\) determines which directions in the augmented row-coordinate space are actually represented.
- A spectral obstruction occurs when one of the embedded eigen-directions lies in \\(\operatorname{im}H\\).

The factorisation is not merely a restatement of the rank condition: it identifies the precise intersection responsible for rank loss.

The 2026 paper uses a closely related factorisation. It writes the reduced pencil in the form

\\[ P\_{\mathcal L}(\lambda)=(\lambda I-T\_{\mathcal L})H \\]

and tests whether its rank remains equal to \\(\operatorname{rank}H\\) for every \\(\lambda\\). It then converts that into a gcd test on maximal minors.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arXiv



I would not claim that your exact intersection formula is new without a broader literature search. But it is a worthwhile formulation to present because it makes the rank-loss mechanism transparent.

## Q3. Can a spectral obstruction always produce a smaller algebraically admissible augmentation?

There is an important logical distinction here.

The unconditional implication written in II.7 is false. A minimum-order algebraically admissible augmentation can fail the spectral condition; indeed, the published two-order-gap example has such an augmentation at \\(q_0=3\\). Since \\(q_0\\) is the algebraic minimum, that failing augmentation cannot produce a smaller algebraically admissible order.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arXiv+1



However, I think the implication you actually need for T is the following conditional one:

> Suppose \\(\mathcal L\\) is a \\(q_0\\)-order augmentation satisfying (5a), and suppose \\(h\<q_0+r_1\\). If (5b) fails, then a \\((5a)\\)-satisfying augmentation of order strictly below \\(q_0\\) exists.

That statement would contradict the definition of \\(q_0\\), and hence prove T.

The distinction matters because the zero-index obstruction already explains failure when

\\[ h\ge q_0+r_1. \\]

There is no reason to expect a smaller algebraic augmentation from those cases; they are exactly the cases T allows to fail.

### Why the conditional implication is difficult

The factorisation gives a vector \\(v\neq0\\) such that

\\[ Jv\in\operatorname{im}H,\qquad \Lambda v=\lambda v. \\]

Equivalently, there are coefficient vectors such that a particular combination of the rows of \\(\mathcal L,CA,C\\) has zero \\(CA\\)- and \\(C\\)-components and an eigenvector coefficient in the \\(\mathcal L\\)-block.

But this is a statement about a particular linear combination in the row-coordinate representation. To obtain a smaller augmentation, you need a new row space that:

1. still contains the prescribed functional rows;
2. satisfies the algebraic inclusion under multiplication by \\(A\\);
3. has dimension strictly below \\(q_0\\).

The eigenvector relation alone does not provide such a row space. It does not tell us which rows can be deleted or replaced while preserving the algebraic inclusion.

I would therefore treat the conditional implication as the central missing lemma for T—not as a routine consequence of the factorisation.

## Q4. What exact computational method should be used at \\(q_0\\)?

My recommendation is to use the nullspace/Grassmann-chart parameterisation, not to begin with resultants in the original entries of \\(\mathcal L\\).

The recent paper follows essentially this strategy: it parameterises the complete family of minimum-order algebraically admissible augmentations by finitely many charts, then tests spectral feasibility on each chart using a gcd of maximal minors.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arXiv+2



I would divide your implementation into three stages.

### Stage 1: Parameterise the entire algebraic family

Let

\\[ K_L=\ker\begin{bmatrix}C\\\L_0\end{bmatrix}. \\]

Every admissible nullspace \\(Z\\) must be a subspace of \\(K_L\\) of the prescribed dimension. Cover the relevant Grassmannian by its standard pivot charts.

On one chart, write

\\[ Z(\Theta)=K_LW_I(\Theta), \\]

where \\(W_I(\Theta)\\) has an identity pivot block and free entries \\(\Theta\\).

The chart parameterisation must cover every admissible subspace, not merely generic ones. This is essential because the \\(q_0\\) algebraic family may lie in a thin subset of the chart.

### Stage 2: Impose (5a) exactly

Use the nullspace criterion from your earlier work:

\\[ \operatorname{im}(AZR_Z)\subseteq\operatorname{im}Z, \\]

where \\(R_Z\\) is a basis of \\(\ker(CAZ)\\), with the precise dimensions and conventions fixed to match your implementation.

Equivalently, impose the corresponding rank equality. On each chart, rank equality can be expressed by polynomial equations after clearing any chart denominators and fixing the pivot minor to be nonzero.

Do not use random chart points to infer that the algebraic family is empty. A thin algebraic subset can be missed by arbitrarily many random samples.

### Stage 3: Impose the spectral condition

For a fixed admissible candidate, the spectral condition is relatively inexpensive:

- construct the pencil;
- compute its maximal minors as univariate polynomials in \\(\lambda\\);
- compute their gcd;
- accept exactly when the gcd is a nonzero constant.

This is the exact criterion established in the paper.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arXiv



For a variable chart point \\(\Theta\\), however, the coefficients of those minors depend polynomially on \\(\Theta\\). That creates a second algebraic feasibility problem. A resultant or subresultant formulation can encode it, but it is not automatically a small computation.

### What I would do without a computer algebra system

Use exact rational arithmetic for all candidate construction and fixed-candidate testing.

- To prove existence at \\(q_0\\), one exact rational candidate satisfying (5a) and having gcd \\(1\\) is enough.
- To prove nonexistence, finitely many failed candidates are not enough. You need a certificate covering the whole admissible family.

For the latter, a useful intermediate goal is to derive a small number of chart equations whose solutions are exactly the algebraically admissible candidates, then determine whether the inequality

\\[ h\<q_0+r_1 \\]

is attainable on that solution set.

I would not attempt a full multivariate resultant of all maximal minors at the outset. First exploit the special structure of (5a), eliminate redundant chart variables using linear equations, and only then form the spectral test.

One further caution: even if T is true, it does not by itself prove that \\(\mathrm{DEC}(q_0)\\) is polynomial-time decidable. It would replace the spectral condition by an attainable-rank condition, but deciding whether there exists a point on the algebraic family with that rank bound may still be a nontrivial algebraic-feasibility problem. A separate algorithmic argument is required.

## Q5. Why is \\(q\_{\min}>q_0\\) in some instances? Is the gap related to eigenvalue structure?

There is currently no classification that I can justify from the cited literature.

I would distinguish three different sources of structure.

1\. The invariant-subspace structure of \\((A,C)\\).

The space

\\[ \mathcal V=\ker\begin{bmatrix}C\\\CA\end{bmatrix} \\]

is central to the spectral test. The pencil criterion

\\[ \operatorname{rank}\bigl[(\lambda I-A)V\mid Z\bigr] = \operatorname{rank}[V\mid Z] \\]

tests how the dynamics induced by \\(A\\) interact with the two nullspaces. Here \\(V\\) spans \\(\mathcal V\\), while \\(Z\\) represents the nullspace associated with the chosen augmentation.

This suggests that invariant subspaces and eigenvectors of \\(A\\) lying in, or interacting with, \\(\mathcal V\\) are relevant. But it does not establish that a repeated eigenvalue, a particular Jordan block, or an invariant subspace contained in \\(\mathcal V\\) is necessary for a positive gap.

2\. The geometry of the minimum-order algebraic family.

This may be at least as important as the spectrum of \\(A\\).

At \\(q_0\\), the algebraic condition can restrict the augmentation to a proper algebraic subset of the Grassmann charts. The spectral condition then has to be tested on that restricted family. It is possible for every member of the family to have a spectral obstruction even though other row spaces of the same dimension would not.

The published example illustrates that the family itself matters: the minimum-order algebraic augmentation need not be unique, and different members of the same family can have different spectral outcomes.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arXiv+1



3\. The location of the eigen-directions relative to the augmentation.

Your \\((\star)\\) formulation suggests a useful way to investigate the gap. For each candidate augmentation, record the eigenspaces

\\[ \ker(\lambda I-\Lambda) \\]

and their intersections with the first-block projection of \\(\operatorname{im}H\\).

This would allow you to distinguish:

- spectral obstructions forced by the dynamics;
- obstructions forced by the algebraically admissible family;
- obstructions caused by the interaction of the two.

### Is the observed 39/56 frequency expected?

Not yet. The sample is small, and it is not a random sample of all functionally observable triples under a clearly specified probability distribution. Also, a thin algebraic family can make uniform sampling in chart coordinates misleading.

The 39 successful instances are meaningful as existence witnesses. But the ratio \\(39/56\\) should not yet be interpreted as an estimate of the probability that a generic instance has \\(q\_{\min}=q_0\\).

For the next experiment, I recommend recording the following for each instance:

| Category          | Quantities                                                              |
| ----------------- | ----------------------------------------------------------------------- |
| Dynamics          | eigenvalues, geometric multiplicities, Jordan structure where available |
| Observability     | \\(n_0\\), \\(r_1\\), dimensions of relevant invariant subspaces        |
| Algebraic minimum | \\(q_0\\), functional observability indices                             |
| Algebraic family  | chart dimensions, defining equations, dimension of the admissible locus |
| Spectral test     | attainable \\(h\\), \\(d\_{\rm fin}\\), gcd of maximal minors           |

Then compare positive-gap and zero-gap instances. This is much more likely to reveal a structural pattern than comparing only the eigenvalues of \\(A\\).

## Q6. Should you prioritise proving T or searching for Type III failures?

I recommend prioritising a targeted search for a Type III counterexample.

The reason is strategic. T is a strong universal statement. If it is false, a single exact counterexample will settle the issue and prevent substantial effort being spent on an impossible proof.

The search should be more deliberate than simply increasing the number of random samples.

### A targeted falsification strategy

At \\(q=q_0\\), seek an exact candidate satisfying

\\[ (5a),\qquad h\<q_0+r_1,\qquad d\_{\rm fin}>0. \\]

This is precisely a Type III failure: the zero-index obstruction disappears, but a finite elementary divisor remains.

I suggest the following order of experiments.

1. Start with instances where the algebraic family has positive dimension. This makes it more practical to explore multiple exact candidates after solving the algebraic constraints.
2. Vary the number of measured outputs. In particular, increase \\(p\\) to \\(3\\) and above. This changes both \\(r_1\\) and the geometry of the nullspace family.
3. Use structured matrices \\(A\\). Test diagonal matrices with distinct eigenvalues, diagonal matrices with repeated eigenvalues, and matrices with nontrivial Jordan blocks. This helps determine whether the obstruction depends on spectral multiplicity or on more general invariant-subspace geometry.
4. Use exact rational data. A numerical near-counterexample is not enough. The final candidate should have an exact rank certificate and a nonconstant gcd of maximal minors.
5. For every failure, compute the full index data. In particular, record the positive minimal indices and \\(d\_{\rm fin}\\), rather than only recording that (5b) failed.

I would not treat the absence of Type III failures in 175 samples as strong evidence of impossibility. It is a useful empirical signal, but the central difficulty is that the relevant admissible family may be thin.

### Why not prove T immediately?

A proof of T would be a major result. But the missing implication identified in Q3 is not yet supported by a construction. I would first try to find a counterexample in a setting where the family is not thin, or where its algebraic equations can be solved exactly.

If no counterexample emerges from a substantially expanded structured search, then the proof effort becomes better motivated.

## Q7. Is confinement to \\(h=q+r_1\\) a known phenomenon?

I would not regard it as a general phenomenon.

Your reported observation is:

- at \\(q=q_0+1=4\\), all 40 sampled admissible augmentations have \\(h=q+r_1\\);
- at \\(q=5\\), all 40 sampled candidates have \\(h\<q+r_1\\) and satisfy (5b).&#x20;

  03_minimum_order_gap_and_conjecture.md



This is an interesting observation about the example, but the 40 samples do not establish that the entire admissible family at \\(q=4\\) is confined to that rank stratum.

There is a useful distinction:

- The necessary condition says every spectrally feasible candidate must have \\(h\<q+r_1\\).
- Your observation says the sampled family at one particular order has \\(h=q+r_1\\).
- A universal confinement theorem would say that every algebraically admissible candidate at that order has \\(h=q+r_1\\).

Only the first is proved in your report. The second is empirical. The third remains open.

The paper's chart-based analysis of the published example establishes spectral failure at the relevant low orders, but that does not automatically prove that every candidate has the same value of \\(h\\).&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arXiv+1



### A useful next test

For the published example at \\(q=4\\), try to establish

\\[ \operatorname{rank}\begin{bmatrix}\mathcal L\\\CA\\\C\end{bmatrix}=8 \\]

symbolically on every admissible chart.

A direct proof could proceed by:

1. writing the chart parameterisation of the admissible nullspaces;
2. imposing (5a);
3. showing that every solution of those equations has the required rank.

If this succeeds, you will have a genuine structural explanation for the \\(q=4\\) failure in that example. It would still not prove a universal confinement theorem.

## Additional technical corrections and recommendations

There are four points I would correct or strengthen in the next report.

### 1. Distinguish the number of positive indices from their sum

You correctly obtain

\\[ k=q+r_1-h \\]

positive left minimal indices, and therefore

\\[ \sum_j\varepsilon_j\ge k. \\]

But the conclusion

\\[ k\le s \\]

only says that the elementary counting obstruction disappears. It does not establish that

\\[ \sum_j\varepsilon_j=s. \\]

That distinction is exactly where T enters. In particular, the report should keep the following statements separate:

\\[ k>s\quad\Longrightarrow\quad (5b)\text{ fails}, \\]

and

\\[ k\le s\quad\not\Longrightarrow\quad (5b)\text{ holds} \\]

without an additional argument.

Your correction to the old Type II taxonomy is right.&#x20;

03_minimum_order_gap_and_conjecture.md



### 2. Make the full-row-rank assumption explicit wherever it is used

The zero-index argument uses

\\[ \varphi_1\mathcal L=0\Longrightarrow\varphi_1=0. \\]

This requires \\(\mathcal L\\) to have full row rank.

At a genuinely minimum-order realization, redundant rows can normally be removed, but the statement of the lemma should still include the assumption. It should not silently be applied to arbitrary \\(q\\)-row matrices.

### 3. Clarify what is meant by the polynomial-time consequence of T

As discussed in Q4, proving T would reduce the spectral condition at \\(q_0\\) to an attainable-rank question. But that does not automatically yield a polynomial-time algorithm.

The existence problem

\\[ \exists\\,\mathcal L: \quad (5a),\quad \operatorname{rank}\begin{bmatrix}\mathcal L\\\CA\\\C\end{bmatrix} \<q_0+r_1 \\]

still involves searching a parameterised algebraic family.

A polynomial-time result would need a further theorem showing that this rank-attainability problem can be solved by a polynomial number of ordinary linear-algebra operations, or by some other polynomial-time procedure.

I recommend changing the report's statement from “a proof would make \\(\mathrm{DEC}(q_0)\\) polynomial” to:

> A proof of T would reduce spectral feasibility at \\(q_0\\) to a rank-attainability problem on the minimum-order algebraic family. Whether that reduced problem is polynomial-time decidable remains to be established.

### 4. Distinguish the fixed-candidate test from the family-existence problem

For a fixed augmentation, the Toeplitz nullity test and the gcd-of-maximal-minors test are exact ways to decide (5b). Your agreement on 30 samples is useful implementation validation.&#x20;

03_minimum_order_gap_and_conjecture.md



But the problem

\\[ \exists\mathcal L\text{ in the minimum-order family satisfying (5b)} \\]

is a different problem. It involves the entire family, not just the fixed-candidate pencil test.

The next report should explicitly distinguish:

- Candidate verification: Does this particular \\(\mathcal L\\) satisfy (5b)?
- Order feasibility: Does at least one admissible \\(\mathcal L\\) of order \\(q\\) satisfy (5b)?
- Minimum-order determination: What is the first \\(q\\) for which such an augmentation exists?

This separation will make the computational and theoretical claims much clearer.

## Recommended next stage

I would organise the next phase around three deliverables.

A. Falsification test for Conjecture T

Search for an exact \\(q_0\\)-order example with

\\[ (5a),\qquad h\<q_0+r_1,\qquad d\_{\rm fin}>0. \\]

Highest priority

B. Structural analysis of the published example

Prove or disprove symbolically that the entire admissible family at \\(q_0+1\\) satisfies \\(h=q+r_1\\). This would turn the current sampling observation into a rigorous result.

C. Exact minimum-order feasibility formulation

Write the chart equations for the complete \\(q_0\\) algebraic family and identify the least expensive exact way to test whether any point satisfies the spectral condition.

My final assessment is that Conjecture T is a worthwhile and mathematically meaningful conjecture, but its proof should not be the immediate objective. The most valuable next result would be either an exact Type III counterexample or a rigorous structural theorem explaining why Type III cannot occur.

The key new insight in this report is the separation between the zero-index obstruction and the remaining finite-elementary-divisor obstruction. T asserts that, at the algebraic minimum, the latter can never survive once the former disappears. That is a precise statement worth investigating—and it is substantially sharper than the earlier conjectures about the size of the minimum-order gap.