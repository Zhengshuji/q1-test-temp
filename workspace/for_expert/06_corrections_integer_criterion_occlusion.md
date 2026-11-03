# Corrections, the integer criterion, and the limits of the occlusion criterion

This note replaces the previous one. It records the corrections, states the results that survive, and asks three
questions. Everything needed to check the claims is written here.

---

# Part I. Setting

For $A\in\mathbb C^{n\times n}$, $C\in\mathbb C^{p\times n}$, $L_0\in\mathbb C^{r\times n}$ with $L_0\ne0$ and
$\operatorname{rank}[C;L_0]=p+r$, and a $q\times n$ matrix $\mathcal L$ whose row space contains $\operatorname{row}L_0$:

$$(5a)\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\quad\forall\lambda\in\mathbb C .$$

$n_0=\operatorname{rank}\mathcal O_C$ with $\mathcal O_C=[C;CA;\dots;CA^{n-1}]$; the relevant order interval is
$[q_0,\,n_0-p]$, where $q_0$ is the least $q$ for which $(5a)$ has a solution.

Notation: $W=\operatorname{row}[C;CA]$, $r_1=\dim W$, $\mathcal Z=\ker[C;\mathcal L]$, $d=\dim\mathcal Z=n-p-q$,
$h=\operatorname{rank}[\mathcal L;CA;C]$, and $d_{\rm fin}$ is the total degree of the finite elementary divisors of
$Q_{\mathcal L}(\lambda)=[\lambda\mathcal L-\mathcal LA;CA;C]$. Two facts are used below:

$$(5b)\iff d_{\rm fin}=0;\qquad h=\dim(\mathcal Z^\perp+W).\tag{1}$$

---

# Part II. Results

## II.1 Corrections to the previous note

| previous claim | correction |
|---|---|
| the instance of the previous note has no admissible order | it has an order-three solution, displayed in II.2; $q_{\min}=3$ |
| at $q=2$ for that instance, $h=6$ | $h=\operatorname{rank}[L_0;CA;C]=5$; the gcd of the maximal minors is $\lambda-1$, so $(5b)$ fails at $\lambda=1$ |
| "three candidates at order three, all failing" | the order-three enumeration was incomplete; a complete scan of $\operatorname{Gr}(2,3)$ gives 18 admissible nullspaces, of which 2 satisfy $(5b)$ |
| the occlusion argument applies as stated | it requires $h=n$ for every admissible augmentation at that order, and a nonzero kernel vector alone does not force a rank drop below $h$ |
| surjectivity of the bad-point map is the criterion | the correct sufficient condition is $\dim\overline{\Phi(\mathbb P(V))}\ge q-r$ |
| "a rational map between projective spaces extends to a morphism" | false above dimension one; the argument is valid only for $\mathbb P^1\to\mathbb P^1$ |
| orders $q=4,5$ of that instance were examined | they lie outside $[q_0,n_0-p]=[2,3]$ |

## II.2 The order-three solution, and why the search missed it

Take $n=7$, $p=r=2$,

$$A=\begin{pmatrix}
1&0&0&-1&0&-1&1\\
1&0&0&0&1&0&0\\
1&1&0&-1&0&0&0\\
0&0&0&0&0&0&0\\
0&0&0&0&0&0&0\\
0&-1&0&0&1&0&0\\
0&-1&0&1&1&1&0
\end{pmatrix},\quad
C=\begin{pmatrix}0&-1&0&0&1&0&0\\ 1&0&0&0&0&0&0\end{pmatrix},\quad
L_0=\begin{pmatrix}-1&0&0&0&-1&0&0\\ 1&0&0&0&0&0&1\end{pmatrix},$$

and
$$\mathcal L_*=\begin{pmatrix}-1&0&0&0&-1&0&0\\ 1&0&0&0&0&0&1\\ 1&0&0&-1&0&-1&1\end{pmatrix},$$
whose third row is the second row of $CA$. Then
$$\operatorname{rank}[C;\mathcal L_*]=5,\qquad \operatorname{rank}[\mathcal L_*;CA;C]=5=h,\qquad
\operatorname{rank}[\mathcal L_*A;\mathcal L_*;CA;C]=5,$$
so $(5a)$ holds. Two $5\times5$ minors of $Q_*(\lambda)$ are constant and nonzero: rows $1,2,3,4,7$ with columns
$1,2,4,5,7$ give $-1$, and rows $1,2,3,4,7$ with columns $1,2,5,6,7$ give $+1$. Hence
$\operatorname{rank}Q_*(\lambda)\ge5$ for all $\lambda$, while $(5a)$ gives
$\operatorname{rank}Q_*(\lambda)\le h=5$; so $(5b)$ holds and $q_{\min}=3$.

The nullspace is $\ker[C;\mathcal L_*]=\operatorname{span}\{e_3,\ -e_4+e_6\}$, a two-dimensional subspace of
$K=\ker[C;L_0]=\operatorname{span}\{e_3,e_4,e_6\}$. A complete scan of $\operatorname{Gr}(2,3)$ — three charts, a
rational grid on each — finds 18 nullspaces satisfying $(5a)$, of which 2 satisfy $(5b)$; one of them corresponds to
the augmentation $[L_0;(0,0,0,1,0,1,0)]$, different from $\mathcal L_*$. The earlier report examined three candidates,
so the miss was a sampling gap, not a nonexistence result.

## II.3 The integer criterion

Fix an order $q$, put $t=q-r$, and let $\mathcal Z^\perp=K^\perp+V'$ with $\dim V'=t$. With
$$S=\operatorname{row}[C;L_0]+W,\qquad s_0=\dim S,\qquad \pi:\mathbb C^n\to\mathbb C^n/S,$$
identity (1) gives
$$h=\dim(S+V')=s_0+\dim\pi(V').$$
Hence the integer obstruction $h\ge q+r_1$ is equivalent to
$$\dim\pi(V')\ \ge\ q+r_1-s_0 .$$
On orders where $V'\cap S=0$ (equivalently $\dim\pi(V')=t$) this reduces to
$$h\ge q+r_1\iff s_0\ \ge\ r_1+r,$$
which does not involve the augmentation: on such an order either every admissible augmentation is excluded by the
integer obstruction, or none is. The hypothesis $V'\cap S=0$ has to be checked for the family in question; it does
not follow from dimensions alone.

**Verification.** On 495 sampled admissible augmentations, $h=s_0+q-r$ held in every case with $V'\cap S=0$; the
identity $h=\dim(\mathcal Z^\perp+W)$ was verified separately on 360 samples.

**Application to the two-order-gap example** ($n=8$, $p=r=2$, $r_1=4$, $q_0=3$, $s_0=6$): at $q=3$ one has
$t=1$ and $q+r_1=7=s_0+t$, so $h=7=q+r_1$ for every admissible augmentation, and an admissible augmentation can be
written down explicitly; at $q=4$, a complete scan of 486 admissible nullspaces gives $h=8=q+r_1$ in every case; at
$q=5$ one has $\dim\pi(V')\le n-s_0=2<t=3$, so $h\le8<9=q+r_1$ and the integer obstruction is impossible. The
order spectrum of that example therefore has an integer explanation, and its failures at $q_0$ and $q_0+1$ are both
of the integer type.

## II.4 Whole-family infeasibility by occlusion

Suppose that at an order $q$ every admissible augmentation has $h=n$ (then $\mathcal Z^\perp+W=\mathbb C^n$, so
$(5a)$ holds for every $\mathcal L$). Put $V=\ker[C;CA]$ and, for $x\in V$ with $L_0x\ne0$,
$$\lambda(x)=\frac{L_0Ax}{L_0x},\qquad z(x)=(\lambda(x)I-A)x .$$
If $z(x)\in K=\ker[C;L_0]$, then for $\mathcal Z=\operatorname{span}z(x)$ one has
$[\lambda(x)\mathcal L-\mathcal LA;CA;C]\,x=0$ with $x\ne0$, and since $h=n$ this forces a rank drop. Let
$Y=\overline{\Phi(\mathbb P(V))}\subseteq\mathbb P(K)$ be the closure of the image of $x\mapsto\operatorname{span}z(x)$.
By the projective dimension theorem, if
$$\dim Y\ +\ (d-1)\ \ge\ \dim\mathbb P(K)-1\iff \dim Y\ \ge\ k-d=q-r\qquad(k=\dim K),$$
then $Y$ meets $\mathbb P(\mathcal Z)$ for every admissible $\mathcal Z$, and the order has no solution.

**The one instance where this is sharp** (an $n=6$, $p=r=2$, $q_0=3$ instance with $r_1=p+r=4$): here
$h=s_0+t=5+1=6=n$, and an exact Jacobian computation gives $\dim Y=1=q-r$, so the order is excluded. This
instance is the one for which the whole family at $q_0$ fails.

**Applicability.** The map requires $z(x)\in K$, i.e. $\lambda(x)L_0x=L_0Ax$ for every row of $L_0$. For $r=1$ this
is automatic; for $r\ge2$ it is two equations for one unknown $\lambda$ and usually fails, and if $V\subseteq\ker L_0$
the map is not defined at all. On 22 random instances with $r=1$ the criterion was applicable in 3 cases (the
obstacle being $h=n$) and was correct in all 3 (two predicted exclusion and the order was indeed excluded; one
predicted feasibility and the order was indeed feasible).

## II.5 What the integer part settles, and what remains

For $r=1$ instances of the sizes we examined, the integer obstruction decides the order whenever it applies, and the
occlusion criterion covers the residual cases only when $h=n$; in the sampled instances with $n=5,6,7$ and
$p,r\le2$, every order in $[q_0,n_0-p]$ that was not excluded by the integer obstruction admitted a solution. We do
not claim this as a general statement: the samples are small and the expert's caution about drawing a universal
conclusion from them is accepted.

---

# Part III. Questions

**Q1.** The occlusion criterion in II.4 needs $z(x)\in K$, which fails for $r\ge2$ in general. The natural
generalization is to replace $K=\ker[C;L_0]$ by $\ker\mathcal L$, i.e. to define a bad point as a pair $(x,\lambda)$
with $x\in V$, $x\ne0$, $\lambda x-Ax\in\ker\mathcal L$. Is there a formulation in which this is a genuine geometric
condition on $\mathcal Z$ rather than a restatement of $(5b)$? That is the one place where we do not see how to
proceed.

**Q2.** Is the criterion of II.3 — $h=s_0+\dim\pi(V')$ and hence
$\dim\pi(V')\ge q+r_1-s_0$, with the case $V'\cap S=0$ reducing to $s_0\ge r_1+r$ — equivalent to a condition
already present in the nullspace parametrisation of the 2026 preprint? We would like to know whether the
formulation has independent value before using it in a write-up, particularly the observation that on orders with
$V'\cap S=0$ the type of failure is uniform over the whole family.

**Q3.** Of the package you listed — the integer criterion, a geometric description of when the obstruction is
unavoidable across an order, the corrected occlusion theorem, exact examples separating the two obstructions, and a
qualified discussion of the boundary phenomenon — which would you write first, and would you present the uniform-type
statement of II.3 as the central theorem or as a lemma?
