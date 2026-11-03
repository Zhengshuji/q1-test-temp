# Where the work stands: an assessment, and eight questions

This note supersedes the previous one; its corrections are restated in II.A so that nothing has to be looked up.
It contains three things: a compact statement of what we regard as settled (II.B), our own reading of where the
work stands and what its weak points are (II.C–II.D), and eight questions (Part III).

---

# Part I. Setting

For $A\in\mathbb C^{n\times n}$, $C\in\mathbb C^{p\times n}$, $L_0\in\mathbb C^{r\times n}$ with $L_0\ne0$ and
$\operatorname{rank}[C;L_0]=p+r$, and a $q\times n$ matrix $\mathcal L$ whose row space contains $\operatorname{row}L_0$:

$$(5a)\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\quad\forall\lambda\in\mathbb C .$$

$q_0$ is the least $q$ for which $(5a)$ has a solution; $n_0=\operatorname{rank}\mathcal O_C$ with
$\mathcal O_C=[C;CA;\dots;CA^{n-1}]$; the order interval used below is $[q_0,\,n_0-p]$.

Notation. $W=\operatorname{row}[C;CA]$, $r_1=\dim W$, $V=\ker[C;CA]$, $K=\ker[C;L_0]$,
$S=\operatorname{row}[C;L_0]+W$, $s_0=\dim S$, $\mathcal Z=\ker[C;\mathcal L]$ with $d=\dim\mathcal Z=n-p-q$,
$h=\operatorname{rank}[\mathcal L;CA;C]$, $\pi:\mathbb C^n\to\mathbb C^n/S$. Two facts:

$$(5b)\iff d_{\rm fin}=0;\qquad h=\dim(\mathcal Z^\perp+W)=s_0+\dim\pi(V').\tag{1}$$

---

# Part II. The work

## II.A Corrections to earlier notes

| earlier claim | correction |
|---|---|
| a certain $n=7$, $p=r=2$ instance has no admissible order | it has an order-three solution (II.B, last row); $q_{\min}=3$ |
| for it, $h=6$ at $q=2$ | $h=5$; the maximal-minor gcd is $\lambda-1$, so $(5b)$ fails at $\lambda=1$ |
| three candidates at order three, all failing | the enumeration was incomplete; a complete scan of $\operatorname{Gr}(2,3)$ gives 18 admissible nullspaces, 2 of which work |
| the occlusion argument holds as stated | it needs $h=n$ at that order; a nonzero kernel vector alone does not force a drop below $h$ |
| surjectivity of the bad-point map is the criterion | the correct sufficient condition is $\dim\overline{\Phi(\mathbb P(V))}\ge q-r$ |
| rational maps of projective spaces always extend to morphisms | false above dimension one; only the curve case was used correctly |
| orders $q=4,5$ of that instance were relevant | they lie outside $[q_0,n_0-p]=[2,3]$ |

## II.B What we regard as settled

| statement | level |
|---|---|
| $(5b)$ at a fixed augmentation $\iff$ a single block Toeplitz nullity identity $\nu_s=(s+1)m-s$, with $m=q+2p-h$; the left indices are recovered by $\nu_d-2\nu_{d-1}+\nu_{d-2}$ | paper proof, independent certificate 66/66 against a Smith-form route |
| $(5b)\iff d_{\rm fin}=0\iff\sum_j\varepsilon_j=\operatorname{rank}\mathcal L$ | paper proof |
| $(5b)$ need only be tested at $\operatorname{spec}\Lambda$, where $Q_{\mathcal L}(\lambda)=D(\lambda)H$; the obstructing divisors can be nonreal | paper proof, 3 checks |
| $h=\dim(\mathcal Z^\perp+W)=s_0+\dim\pi(V')$, hence the integer obstruction $h\ge q+r_1$ is equivalent to $\dim\pi(V')\ge q+r_1-s_0$; if $V'\cap S=0$ it is equivalent to $s_0\ge r_1+r$ and is then a property of the order, not of the augmentation | paper proof, 495 sampled augmentations |
| the published two-order-gap example fails at $q_0$ and at $q_0+1$ by the integer obstruction ($h=q+r_1$ at both), and admits an explicit augmentation at $q_0$ | paper proof at $q_0$, complete scan 486/486 at $q_0+1$ |
| an $n=6$, $p=r=2$ instance has $h<q_0+r_1$ at $q_0$ and nevertheless fails; the whole family fails there | counterexample with three independent checks; the family-wide statement is proved (see the next row) |
| for that instance $(5a)$ is automatic at $q_0$ ($h=n$), and the bad-point map $\mathbb P(V)\to\mathbb P(K)$ is a nonconstant map $\mathbb P^1\to\mathbb P^1$, hence surjective, so every nullspace carries a rank-dropping $\lambda$ | paper proof with an exact certificate |
| occlusion criterion: if $h=n$ at an order and $\dim Y\ge q-r$ with $Y=\overline{\Phi(\mathbb P(V))}$, then the order has no solution | paper proof (projective dimension theorem); the $n=6$ instance has $\dim Y=1=q-r$ |
| an $n=7$, $p=r=2$ instance has $q_{\min}=3$ with an explicit $\mathcal L$ whose two constant maximal minors certify $(5b)$ | exact certificate, independent regression |

## II.C Our reading of the position

We state our own assessment, so that it can be corrected as directly as the previous claims were.

* **The problem splits cleanly in two.** The integer obstruction is decided by three integers
  ($s_0$, $r_1$, $r$) together with the placement of $V'$ in $S$; the spectral obstruction is what remains.
  This split is the most useful thing we have obtained, because it removes the augmentation from half of the
  problem.
* **The integer criterion is our most defensible standalone statement.** It has a two-line proof, it is
  checkable without any spectral computation, and on orders with $V'\cap S=0$ it classifies the failure type of the
  entire family at once. On the question you raised — whether it is new — we can only say that we have not seen it
  stated; the dimension identity itself is elementary.
* **The occlusion criterion is a sufficient condition of narrow reach.** It requires $h=n$, which held in 3 of 22
  random instances with $r=1$; and it requires the bad-point map to land in $K$, which for $r\ge2$ is two
  equations for one unknown $\lambda$ and usually fails. It is a genuine mechanism — it is the only one for which we
  have a proof of whole-family infeasibility — but we do not think it can be the main theorem.
* **The published example is no longer a mystery.** Its order spectrum follows from integers alone, and its
  failures are of the integer type. This is the cleanest single illustration we have, and we would put it first.
* **The gap to the complexity question is the $r\ge2$ occlusion problem.** Without a per-order criterion that also
  covers $h<n$, we have no way to state a decision procedure, hence nothing to analyse for complexity. That is the
  step that separates the present state from $q1$.
* **Our experimental evidence is weaker than it looks.** The claim that the integer obstruction is the only one in
  "generic" instances rests on families with $n\le9$, $p,r\le3$; you have already said the sample is too small to
  support a universal statement, and we accept that. We now treat it as a guess, not as a claim.
* **We have made avoidable errors, and their pattern is uniform.** Three of the corrections in II.A come from
  incomplete enumeration or from a hypothesis left implicit ($h=n$, the order interval, the constant-minor
  certificate). We have since added a regression test built on the explicit order-three augmentation and a
  per-order procedure that enumerates the Grassmannian chart by chart with exact arithmetic.

## II.D What we would write, and in what order

Our own ordering, offered for judgement:

1. the integer criterion and the order spectrum of the published example (II.B, rows 4–5);
2. the $n=6$ counterexample together with its whole-family proof and the occlusion criterion with its hypotheses
   (rows 6–9);
3. the exact per-order examples, including the order-three augmentation with the two constant minors, as the
   section that makes the two obstructions concrete (last row);
4. the boundary observation as a conjecture with the sample sizes stated (not as a theorem);
5. the complexity question stated as open, with the reduction to the $r\ge2$ occlusion problem named as the gap.

We would not write anything that presents functional observability itself, or the design rank conditions, as our
contribution.

---

# Part III. Questions

**Q1 (the gap).** The obstruction of II.B is defined through the pair $(x,\lambda)$ with $x\in V$, $x\ne0$ and
$\lambda x-Ax\in\ker\mathcal L$. We would like a formulation in which this is a condition on $\mathcal Z$ alone —
so that the occlusion criterion survives when $r\ge2$ and when $h<n$. Is there a standard way to organise this
(e.g. through the pencil $[\lambda\mathcal L-\mathcal LA]$ restricted to $V$, or through a map into
$\mathbb C^n/\ker\mathcal L$ with $\mathcal Z$ as the parameter)? This is the one point on which we have no plan.

**Q2 (priority of the integer obstruction).** Is the threshold $h\ge q+r_1$ — or equivalently
$\dim\pi(V')\ge q+r_1-s_0$ — familiar from the observer literature under another name? If it is a classical
condition in disguise, we would rather present it as such than claim it.

**Q3 (uniformity over the family).** On orders with $V'\cap S=0$, all admissible augmentations share the same
failure type. Does the nullspace parametrisation of the 2026 preprint make this visible? It is the statement we
would most like to be sure about, since it is the one that turns a search into a computation.

**Q4 (complexity).** Is any restricted version of the minimal-order problem known to be hard — for instance with
fixed $p,r$, or with $A$ in companion form, or with $\mathcal L$ restricted to a coordinate subspace? A hardness
result for a restricted class would tell us whether the per-order criterion is aiming at the right object.

**Q5 (the order interval).** Is $n_0-p$ always the correct upper end, and is $q_{\min}\le n_0-p$ guaranteed for
functionally observable data? We ask because one of our searches initially ranged over $[q_0,n-p]$ and produced a
spurious case.

**Q6 (terminology).** We have been writing "integer obstruction" and "spectral obstruction" for
$h\ge q+r_1$ and for $d_{\rm fin}>0$ with $h<q+r_1$. Is there established terminology we should adopt instead?

**Q7 (what is enough for a note).** Of the five items in II.D, which would you regard as sufficient for a short
note, and which would you leave out as too speculative? In particular, would you include the $n=6$ counterexample
on its own, given that its mechanism (occlusion) has narrow reach?

**Q8 (where we could still be wrong).** Given the corrections in II.A, is there a place where our checks are
likely to be systematically wrong? We are aware of two risks: the treatment of $\lambda=0$ together with singular
$A$, and the convention for stacking ranks (rows versus columns). A third opinion on where to look would be worth
more than another experiment.
