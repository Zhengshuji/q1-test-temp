# Display-math audit — `paper/q1_parametric_algorithms.tex`

Audit of every display-math block in the 984-line IEEEtran manuscript. The `.tex` file was not modified.

## What was counted

- **Definition of a block.** `\[ ... \]`, and `equation`-type environments. The file contains no `\begin{equation}`; it contains three `\begin{equation*}` blocks that each carry a hand-written `\tag{...}` (R0), (B.1), (B.2). Because a `\tag` prints a number, these three are counted as display blocks (and as numbered).
- **Blocks found: 92** in 984 lines (one block, L383–387, begins mid-`\item` at column 241).
- **Line numbers** are physical source lines; `43 (43–46)` means the block *starts* on line 43 and closes on line 46.
- **Section numbers** are the LaTeX `\section` order (IEEEtran prints them I, II, III, ...); appendices are A, B, C.
- **No block contains a fraction** (`\frac` does not occur in the file), so the Form column records only: single-line vs multi-line, block matrix, sum / `\bigvee`, determinant, `aligned`.

## Classification rule used

Applied in this order, so that each block gets exactly one class:

1. **INLINE** — a single formula line with no matrix, sum/`\bigvee`, determinant, fraction or `aligned`, consisting of symbol definitions, one-clause equalities, or a short estimation chain, that reads correctly inside the sentence. Test: can it be written `$...$` with no loss of legibility? If yes, it is INLINE.
2. **DISPLAY-NUMBERED** — a genuine display that (a) already carries a printed number or `\tag`, or (b) is the reference target of a number or of a definite noun phrase in the text ("the certificate", "the shifted identity above", "the identity", "the Cauchy–Binet kernel"), and no other block already owns that number.
3. **DISPLAY-UNNUMBERED** — a genuine display (matrix, multi-line, big operator, or a definition the reader must see) that is never the target of a numeric or phrase-level back-reference; this includes blocks that *restate* a numbered equation, which need `\eqref` rather than a second number.

Table columns: `#`, start line (with block span), first ~60 characters of the LaTeX source, form, section, class, and the reason plus the suggested `\label` for numbered rows.

## The blocks

| # | Line | Preview (LaTeX source, ≤60 chars) | Form | Section | Class | Reason / suggested `\label` |
|---:|---|---|---|---|---|---|
| 1 | 24 (24–26) | `\kappa_{\rm obs}=r\operatorname{rank}[N\ AN],` | single-line | Abstract (front matter) | INLINE | Abstract; one-clause definition of $\kappa_{\rm obs}$ that reads naturally mid-sentence. Repeated verbatim at L497. |
| 2 | 38 (38–40) | `L=\begin{bmatrix}L_0\\ R\end{bmatrix}\in\mathbb R^{q\times …` | single-line, block matrix | §1.1 The problem | DISPLAY-UNNUMBERED | 2-row block matrix defining $L$; the bracket structure must be seen. Never cited by number. |
| 3 | 43 (43–46) | `(5a)\quad \operatorname{rank}\begin{bmatrix}LA\\ L\\ CA\\ …` | multi-line, 4-row block matrix | §1.1 The problem | DISPLAY-NUMBERED | Hand-typed `(5a)` is part of the math, not an equation number; cited at 27 places (L58, L91, L130, L172, L177, L189, L195, L203, L210, L439, L484, L485, L505, L522, L524, L548, L590, L595, L600, L649, L665, L684, L691, L868, L917, L936, L970). → `\label{eq:5a}` |
| 4 | 47 (47–51) | `(5b)\quad \operatorname{rank}\begin{bmatrix}\lambda L-LA\\ …` | multi-line, 3-row block matrix | §1.1 The problem | DISPLAY-NUMBERED | Hand-typed `(5b)`; cited at 26 places (L58, L91, L130, L182, L189, L206, L215, L316, L342, L347, L439, L484, L485, L505, L520, L522, L524, L548, L590, L596, L600, L693, L708, L776, L873, L936). → `\label{eq:5b}` |
| 5 | 119 (119–122) | `A,C,L_0\in\mathbb Q,\qquad L=[L_0;R]\in\mathbb R^{q\times …` | single-line | §2.1 Input, output, and complexity conventions | INLINE | Three comma-separated conventions; no operator or matrix, so it fits as $A,C,L_0\in\mathbb Q$, $L=[L_0;R]\in\mathbb R^{q\times n}$, $\lambda\in\mathbb C$. |
| 6 | 127 (127–132) | `\begin{aligned} \mathrm{DEC}(q)=\Bigl\{(A,C,L_0,q):\ …` | multi-line, aligned | §2.1 Input, output, and complexity conventions | DISPLAY-UNNUMBERED | Aligned set-builder defining $\mathrm{DEC}(q)$; the two-line brace is a genuine display. Later text points at the symbol, never at a number. |
| 7 | 137 (137–139) | `\mathrm{MINDEC}(Q)=\bigvee_{q=r_0}^{\min(Q,n)}\mathrm{DEC}(q …` | single-line, big operator | §2.1 Input, output, and complexity conventions | DISPLAY-UNNUMBERED | Built around $\bigvee$ with limits $q=r_0..\min(Q,n)$; the limits need display height. Not cited by number. |
| 8 | 145 (145–147) | `K_0=\ker\begin{bmatrix}C\\ CA\end{bmatrix},\qquad k=\dim …` | single-line, block matrix | §2.2 Observer compression | INLINE | Two symbol definitions; the paper already writes $\ker[C;CA]$ inline at L484 and L592, so the stacked bracket is not needed. |
| 9 | 150 (150–153) | `H=LN\in\mathbb R^{q\times k},\qquad H_A=LAN\in\mathbb …` | single-line | §2.2 Observer compression | INLINE | Three symbol definitions ($H$, $H_A$, $\omega$); reads as “define $H=LN$, $H_A=LAN$, $\omega=\operatorname{rank}H$”. |
| 10 | 157 (157–159) | `(H_i,(H_A)_i)=r_i[N\ AN].` | single-line | §2.3 The free-row space | INLINE | 25 chars; pure symbol identity for the free row pair. Repeated at L713. |
| 11 | 162 (162–165) | `\mathcal T=\operatorname{row}[N\ AN]\subseteq\mathbb R^{2k}, …` | single-line | §2.3 The free-row space | INLINE | Two symbol definitions ($\mathcal T$, $d_0$); one line, no operator. |
| 12 | 174 (174–176) | `\operatorname{row}H_A\subseteq\operatorname{row}H.` | single-line | §3 Lemma A: compression and pencil criterion | INLINE | 50 chars; the row-space form of $(5a)$ inside Lemma A(i). |
| 13 | 179 (179–181) | `H_A=FH.` | single-line | §3 Lemma A: compression and pencil criterion | INLINE | 7 chars; `H_A=FH`. |
| 14 | 184 (184–186) | `P(\lambda)=\lambda H-H_A` | single-line | §3 Lemma A: compression and pencil criterion | INLINE | 24 chars; definition of the pencil $P$. |
| 15 | 191 (191–193) | `\operatorname{rank}H_A=\operatorname{rank}H.` | single-line | §3 Lemma A: compression and pencil criterion | INLINE | 44 chars; one-line rank equality in Lemma A(iv). |
| 16 | 199 (199–202) | `\operatorname{rank}\begin{bmatrix}M\\B_0\end{bmatrix} …` | single-line, block matrix | §3 Lemma A: compression and pencil criterion | DISPLAY-NUMBERED | The rank identity is re-used verbatim in A.1 (“use the identity”, L665) and restated there at L667; one number should serve both. → `\label{eq:rank-add}` |
| 17 | 205 (205–207) | `(5b)_\lambda\iff\operatorname{rank}(\lambda …` | single-line | §3 Lemma A: compression and pencil criterion | DISPLAY-NUMBERED | Hand-typed tag `(5b)_\lambda`. It is a one-line restatement of $(5b)$: either inline it or fold it into the (5b) display. → `\label{eq:5b-lambda}` |
| 18 | 212 (212–214) | `\lambda H-H_A=(\lambda I-F)H .` | single-line | §3 Lemma A: compression and pencil criterion | INLINE | 30 chars; the factorisation used to read $(5b)$. |
| 19 | 222 (222–224) | `\kappa_{\rm obs}=r d_0` | single-line | §4 Lemma B: free-row parametrization | INLINE | 22 chars; $\kappa_{\rm obs}=rd_0$. |
| 20 | 227 (227–229) | `k\le d_0\le\kappa_{\rm obs}` | single-line | §4 Lemma B: free-row parametrization | INLINE | 27 chars; two-sided inequality. |
| 21 | 245 (245–247) | `X=H_{:,J}\in\mathbb R^{q\times\omega}` | single-line | §5.1 Pivot factorization | INLINE | 37 chars; definition of the pivot block $X$. |
| 22 | 250 (250–252) | `H=XB,\qquad B\in\mathbb C^{\omega\times k},\qquad …` | single-line | §5.1 Pivot factorization | INLINE | 55 chars; factorisation with $B_{:,J}=I_\omega$. |
| 23 | 258 (258–260) | `G=FX\in\mathbb R^{q\times\omega}.` | single-line | §5.2 The $G=FX$ substitution | INLINE | 33 chars; definition of $G$. |
| 24 | 263 (263–265) | `H_A=GB,\qquad P(\lambda)=(\lambda X-G)B.` | single-line | §5.2 The $G=FX$ substitution | INLINE | 34 chars; two one-line identities. |
| 25 | 271 (271–273) | `X_iB=h_i^0,\qquad G_iB=g_i^0,` | single-line | §5.3 Parametric linear system | INLINE | 23 chars; the two fixed-row equations. |
| 26 | 276 (276–278) | `D\begin{bmatrix}(X_iB)^{\mathsf T}\\ (G_iB)^{\mathsf …` | single-line, block matrix | §5.3 Parametric linear system | DISPLAY-UNNUMBERED | Block matrix, but this is the body-text instance of (B.2) (L927) and it carries no number; text cites it as “the free-row equations” (L432) and inside “(B.1)–(B.2)” (L614, L932, L936, L938, L970). → must share `eq:B2`, not get a second number. |
| 27 | 281 (281–283) | `M(X,G)b=c(X,G).` | single-line | §5.3 Parametric linear system | INLINE | 15 chars; the parametric system $M(X,G)b=c(X,G)$. |
| 28 | 289 (289–291) | `\exists b:\ Mb=c` | single-line | §5.4 Rank consistency | INLINE | 16 chars; hypothesis of Lemma C. |
| 29 | 294 (294–297) | `\operatorname{rank}(MM^{\mathsf T}) …` | single-line | §5.4 Rank consistency | INLINE | One-line rank criterion; together with L289 it forms the iff of Lemma C, both inline-able. |
| 30 | 300 (300–303) | `\bigvee_{t=0}^{d_1} \left[e_t(\Gamma)>0\wedge …` | single-line, disjunction | §5.4 Rank consistency | DISPLAY-UNNUMBERED | Disjunction over $t=0..d_1$ of three sign conditions; the big operator needs display height. Cited by phrase at L747 (“the displayed disjunction in Lemma C”). |
| 31 | 312 (312–315) | `\operatorname{rank}P(\lambda)=\operatorname{rank}((\lambda …` | single-line, chain | §5.5 Spectral reduction | DISPLAY-UNNUMBERED | 3-term rank chain; the same identity is displayed again at L727 and L914, never cited. |
| 32 | 318 (318–320) | `\operatorname{rank}(\lambda X-G)=\omega\quad\forall\lambda\i …` | single-line | §5.5 Spectral reduction | INLINE | 67 chars; the spectral condition in one clause. |
| 33 | 325 (325–327) | `\sum_i g_i f_i=1.` | single-line, sum | §6.1 Bezout degree bound | INLINE | 17 chars; Bézout identity $\sum_i g_if_i=1$. |
| 34 | 336 (336–338) | `B_{(i,j),t}=c_{i,t-j},` | single-line | §6.2 Gram certificate | INLINE | 22 chars; definition of the Gram matrix entries. Repeated at L759. |
| 35 | 341 (341–344) | `(5b)\iff e_0\in\operatorname{row}B \iff\exists x\in\mathbb …` | single-line, chain | §6.2 Gram certificate | DISPLAY-NUMBERED | This chain defines the Gram certificate; the text cites “the certificate”/“the spectral certificate” at L433, L437, L515, L522, L824 and restates it at L517. → `\label{eq:gram-cert}` |
| 36 | 351 (351–355) | `\operatorname{row}B =\Bigl\{\,\text{coefficient vector of …` | multi-line, set-builder | §6.2 Gram certificate | DISPLAY-UNNUMBERED | Row-space identity that *is* the statement of Lemma D2; a set-builder over polynomials must be displayed. Referred to as “Lemma D2” (L347). |
| 37 | 362 (362–365) | `K(\lambda,\mu)=\sum_{\|J\|=\omega} \det\left(P(\lambda)_{:,J}^ …` | single-line, sum + det | §6.3 Cauchy–Binet compression | DISPLAY-NUMBERED | Defines $K(\lambda,\mu)$; cited by name as “Cauchy–Binet kernel $K(\lambda,\mu)$” at L641 and L844, and restated at L374 and L793. → `\label{eq:cb-kernel}` |
| 38 | 368 (368–371) | `\det\!\left(P(\lambda)_{:,J}^{\mathsf T}P(\mu)_{:,J}\right) …` | single-line, sum + det | §6.3 Cauchy–Binet compression | DISPLAY-UNNUMBERED | Cauchy–Binet step for a fixed column set $J$; an intermediate step, not cited by number. |
| 39 | 374 (374–376) | `K(\lambda,\mu)=\sum_{I,J}f_{I,J}(\lambda)f_{I,J}(\mu),` | single-line, sum | §6.3 Cauchy–Binet compression | DISPLAY-UNNUMBERED | Assembled kernel identity; derived form of `eq:cb-kernel` (L362), same object re-displayed. |
| 40 | 383 (383–387) | `(B^{\mathsf T}B)_{t,t'} =\sum_{j=0}^{\omega-1}\sum_ic_{i,t-j …` | multi-line, 3 equations | §6.3 Cauchy–Binet compression | DISPLAY-NUMBERED | Three-step shifted identity, cited as “the shifted identity above” at L395; repeated at L801. NB the block starts mid-`\item` (column 241 of line 383). → `\label{eq:shifted}` |
| 41 | 420 (420–422) | `\mathcal L^{O(q^2)}` | single-line | §7 Theorem 1: fixed observer order | INLINE | 19 chars, immediately followed by “bit operations”. |
| 42 | 443 (443–445) | `N=2q\omega+2\omega\le2q^2+2q .` | single-line | §7 Theorem 1: fixed observer order | INLINE | 30 chars; variable count. Repeated at L826. |
| 43 | 448 (448–450) | `(sD)^{O(N)}=\operatorname{poly}(n)^{O(q^2)}=\mathcal …` | single-line, chain | §7 Theorem 1: fixed observer order | INLINE | One-line estimation chain; reads as an inline bound. |
| 44 | 492 (492–494) | `f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)` | single-line | §8 Theorem 2: fixed effective dimension | INLINE | One term, followed by “bit operations”. Repeated at L540 and L853. |
| 45 | 497 (497–499) | `\kappa_{\rm obs}=r\operatorname{rank}[N\ AN]` | single-line | §8 Theorem 2: fixed effective dimension | INLINE | Duplicate of L24 (definition of $\kappa_{\rm obs}$). |
| 46 | 509 (509–511) | `G_H=H^{\mathsf T}H,\qquad G_S=H^{\mathsf T}H+H_A^{\mathsf …` | single-line | §8 Theorem 2: fixed effective dimension | INLINE | 58 chars; the two Gram definitions of Theorem 2. |
| 47 | 512 (512–514) | `e_\omega(G_H)>0,\qquad e_{\omega+1}(G_S)=0,` | single-line | §8 Theorem 2: fixed effective dimension | INLINE | 37 chars; the two sign conditions. |
| 48 | 517 (517–519) | `B^{\mathsf T}Bx=e_0` | single-line | §8 Theorem 2: fixed effective dimension | DISPLAY-UNNUMBERED | Abbreviated second appearance of `eq:gram-cert`; text calls it “the $2\omega$-variable certificate” (L515), and this instance carries no number. → must share `eq:gram-cert`. |
| 49 | 528 (528–530) | `N=\kappa_{\rm obs}+2\omega=f(\kappa_{\rm obs})` | single-line | §8 Theorem 2: fixed effective dimension | INLINE | 46 chars; variable count. Repeated at L848. |
| 50 | 535 (535–537) | `B(\log B)(\log\log B)(sD)^{O(N)}` | single-line | §8 Theorem 2: fixed effective dimension | INLINE | Renegar's bound formula on one line. Repeated at L809. |
| 51 | 540 (540–542) | `f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)` | single-line | §8 Theorem 2: fixed effective dimension | INLINE | One term; duplicate of L492. |
| 52 | 559 (559–564) | `\tag{R0} -S_0G=I_\omega,\qquad S_{j-1}X-S_jG=0\quad(1\le …` | multi-line, 3 equations | §8.1 The zero-free-row case: an exact polynomial-time pencil test | DISPLAY-NUMBERED | `equation*` + `\tag{R0}`: prints a number but creates no `\label`. Cited at 8 places (L569, L579, L581, L606, L608, L867, L942, L970). → `\label{eq:R0}` |
| 53 | 571 (571–573) | `N_{\rm var}=(2\omega-1)q\omega=O(q\omega^2)` | single-line | §8.1 The zero-free-row case: an exact polynomial-time pencil test | INLINE | 43 chars; $N_{\rm var}$ count. |
| 54 | 576 (576–578) | `N_{\rm eq}=2\omega^3 .` | single-line | §8.1 The zero-free-row case: an exact polynomial-time pencil test | INLINE | 22 chars; $N_{\rm eq}$ count. |
| 55 | 585 (585–587) | `\deg S\le 2d\omega-d-1,` | single-line | §8.1 The zero-free-row case: an exact polynomial-time pencil test | INLINE | 23 chars; degree bound. |
| 56 | 618 (618–620) | `T\le\min\{\mathcal L^{O(q^2)},\ f(\kappa_{\rm …` | single-line, min | §9 Theorem 3 and the combined bound | INLINE | 85 chars; the one-line bound of Corollary 4. |
| 57 | 660 (660–662) | `K_0^{\perp}=\mathcal J` | single-line | §A.1 Matrix-to-subspace bridge for Lemma A | INLINE | 22 chars; $K_0^{\perp}=\mathcal J$. |
| 58 | 667 (667–671) | `\operatorname{rank}\begin{bmatrix}J\\ M\end{bmatrix} …` | single-line, block matrix | §A.1 Matrix-to-subspace bridge for Lemma A | DISPLAY-UNNUMBERED | Second occurrence of `eq:rank-add` (L199), in its fuller form; A.1 calls it “the identity” (L665), so it wants the same number, not a new one. → must share `eq:rank-add`. |
| 59 | 674 (674–677) | `\operatorname{rank}[LA;L;CA;C] =\operatorname{rank}J+\operat …` | single-line | §A.1 Matrix-to-subspace bridge for Lemma A | DISPLAY-UNNUMBERED | One rank identity; a proof step, never cited. |
| 60 | 680 (680–683) | `\operatorname{rank}[L;CA;C] =\operatorname{rank}J+\operatorn …` | single-line | §A.1 Matrix-to-subspace bridge for Lemma A | DISPLAY-UNNUMBERED | One rank identity; a proof step, never cited. |
| 61 | 688 (688–690) | `(LA-FL)N=0.` | single-line | §A.1 Matrix-to-subspace bridge for Lemma A | INLINE | 11 chars; `(LA-FL)N=0`. |
| 62 | 695 (695–700) | `\operatorname{rank}M(\lambda) =\operatorname{rank}J+\operato …` | multi-line, 2 equations | §A.1 Matrix-to-subspace bridge for Lemma A | DISPLAY-UNNUMBERED | Two rank identities in one display; a proof step, never cited. |
| 63 | 703 (703–707) | `\operatorname{rank}M(\lambda)=\operatorname{rank}R \iff …` | multi-line, iff chain | §A.1 Matrix-to-subspace bridge for Lemma A | DISPLAY-UNNUMBERED | Two-line iff chain; a proof step, never cited. |
| 64 | 713 (713–715) | `(H_i,(H_A)_i)=r_i[N\ AN].` | single-line | §A.2 Lemma B: free-row parametrization | INLINE | Duplicate of L157. |
| 65 | 727 (727–731) | `\operatorname{rank}P(\lambda) =\operatorname{rank}((\lambda …` | single-line, chain | §A.3 Lemma C: rank factorization and consistency | DISPLAY-UNNUMBERED | Duplicate of L312 (Appendix A.3). |
| 66 | 734 (734–738) | `\operatorname{im}M=\operatorname{im}(MM^{\mathsf T}), \qquad …` | multi-line, 2 equations | §A.3 Lemma C: rank factorization and consistency | DISPLAY-UNNUMBERED | Two image identities in one display; a proof step. |
| 67 | 741 (741–746) | `\exists b:\ Mb=c \iff \operatorname{rank}(MM^{\mathsf T}) …` | multi-line, iff chain | §A.3 Lemma C: rank factorization and consistency | DISPLAY-UNNUMBERED | Restatement of Lemma C (L289+L294) inside A.3; cited only as “Lemma C”/“the rank-consistency condition” (L430, L437). |
| 68 | 752 (752–754) | `1=\sum_i (u a_i+v b_i) f_i,` | single-line, sum | §A.4 Lemma D: Bezout, Gram certificate, Cauchy–Binet | INLINE | 27 chars; the Bézout expansion. |
| 69 | 759 (759–761) | `B_{(i,j),t}=c_{i,t-j},` | single-line | §A.4 Lemma D: Bezout, Gram certificate, Cauchy–Binet | INLINE | Duplicate of L336. |
| 70 | 764 (764–768) | `\operatorname{row}B =\left\{\text{coefficient vector of …` | multi-line, set-builder | §A.4 Lemma D: Bezout, Gram certificate, Cauchy–Binet | DISPLAY-UNNUMBERED | Duplicate of the Lemma D2 statement at L351. |
| 71 | 771 (771–775) | `e_0\in\operatorname{row}B \iff \exists g_i,\ \deg …` | multi-line, 3 clauses | §A.4 Lemma D: Bezout, Gram certificate, Cauchy–Binet | DISPLAY-UNNUMBERED | Equivalence chain for $e_0\in\operatorname{row}B$; a proof step. |
| 72 | 780 (780–783) | `\det(AC)=\sum_{\|J\|=\omega}\det(A_{:,J})\det(C_{J,:}), \qquad …` | multi-line, sum + det | §A.4 Lemma D: Bezout, Gram certificate, Cauchy–Binet | DISPLAY-UNNUMBERED | The general rectangular Cauchy–Binet identity with side conditions on $A,C$; cited as classical (L778, L804) but not by number. |
| 73 | 786 (786–790) | `\det\left(P(\lambda)_{:,J}^{\mathsf T}P(\mu)_{:,J}\right) …` | multi-line, sum + det | §A.4 Lemma D: Bezout, Gram certificate, Cauchy–Binet | DISPLAY-UNNUMBERED | Duplicate of L368 (A.4). |
| 74 | 793 (793–798) | `K(\lambda,\mu)=\sum_{\|J\|=\omega} \det\left(P(\lambda)_{:,J}^ …` | multi-line, 3-term | §A.4 Lemma D: Bezout, Gram certificate, Cauchy–Binet | DISPLAY-UNNUMBERED | Three-term form of the kernel `eq:cb-kernel` (L362); duplicate. |
| 75 | 801 (801–803) | `(B^{\mathsf T}B)_{t,t'}=\sum_{j=0}^{\omega-1}S_{t-j,t'-j}.` | single-line, sum | §A.4 Lemma D: Bezout, Gram certificate, Cauchy–Binet | DISPLAY-UNNUMBERED | Duplicate of `eq:shifted` (L383), which is the block cited at L395. |
| 76 | 809 (809–811) | `B(\log B)(\log\log B)(sD)^{O(N)},` | single-line | §A.5 Complexity estimates | INLINE | Duplicate of L535. |
| 77 | 826 (826–828) | `N=q\omega+q\omega+2\omega=2q\omega+2\omega\le2q^2+2q .` | single-line, chain | §A.5 Complexity estimates › Fixed $q$ | INLINE | 54 chars; duplicate of L443. |
| 78 | 831 (831–833) | `(sD)^{O(N)}=\operatorname{poly}(n)^{O(q^2)}=\mathcal …` | single-line, chain | §A.5 Complexity estimates › Fixed $q$ | INLINE | Duplicate of L448. |
| 79 | 836 (836–838) | `\mathcal L^{O(q^2)}` | single-line | §A.5 Complexity estimates › Fixed $q$ | INLINE | Duplicate of L420. |
| 80 | 848 (848–850) | `N=\kappa_{\rm obs}+2\omega=f(\kappa_{\rm obs})` | single-line | §A.5 Complexity estimates › Fixed $\kappa_{\rm obs}$ | INLINE | Duplicate of L528. |
| 81 | 853 (853–855) | `f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)` | single-line | §A.5 Complexity estimates › Fixed $\kappa_{\rm obs}$ | INLINE | Duplicate of L540. |
| 82 | 861 (861–863) | `\operatorname{adj}(Q_I)E_IQ=f_II_\omega,\qquad f_I=\det Q_I,` | single-line, adj + det | §A.5.1 The $r=0$ branch: proof details | DISPLAY-UNNUMBERED | 54 chars, but it is a substantive adjugate identity ($\operatorname{adj}$, $\det$); a proof step. |
| 83 | 875 (875–877) | `Q(\lambda)=\lambda X-G` | single-line | §B Real-algebraic certificate | INLINE | 22 chars; definition of the pencil $Q$. |
| 84 | 882 (882–884) | `S(\lambda)Q(\lambda)=I_\omega.` | single-line | §B Real-algebraic certificate | INLINE | 30 chars; polynomial left inverse. Repeated at L908. |
| 85 | 887 (887–889) | `S_I Q=f_I I_\omega,` | single-line | §B Real-algebraic certificate | INLINE | 19 chars; $S_IQ=f_II_\omega$. |
| 86 | 894 (894–900) | `X\in\mathbb R^{q\times\omega},\quad B\in\mathbb …` | multi-line, 5 declarations | §B Real-algebraic certificate | DISPLAY-UNNUMBERED | Five quantified-variable declarations; must be displayed as a block. |
| 87 | 903 (903–905) | `H=XB,\qquad H_A=GB,\qquad UX=I_\omega,\qquad BV=I_\omega,` | single-line, 4 constraints | §B Real-algebraic certificate | INLINE | 39 chars; four one-line constraints, read as a comma-separated list. |
| 88 | 908 (908–910) | `S(\lambda)(\lambda X-G)=I_\omega,` | single-line | §B Real-algebraic certificate | INLINE | Duplicate of L882. |
| 89 | 913 (913–916) | `\operatorname{rank}P(\lambda)=\operatorname{rank}((\lambda …` | single-line, chain | §B Real-algebraic certificate | DISPLAY-UNNUMBERED | Duplicate of L312, with $=\omega$ appended. |
| 90 | 921 (921–924) | `X_iB=h_i^0,\qquad G_iB=g_i^0\qquad(1\le i\le r_0), \tag{B.1}` | single-line | §B Real-algebraic certificate | DISPLAY-NUMBERED | `equation*` + `\tag{B.1}`: prints a number, creates no `\label`. Cited inside (B.1)–(B.2) at L614, L932, L936, L938, L942, L970. → `\label{eq:B1}` |
| 91 | 927 (927–931) | `D\begin{bmatrix}(X_iB)^{\mathsf T}\\ (G_iB)^{\mathsf …` | single-line, block matrix | §B Real-algebraic certificate | DISPLAY-NUMBERED | `equation*` + `\tag{B.2}`: prints a number, creates no `\label`. Cited at L614, L932, L936, L938, L942, L970; body twin at L276. → `\label{eq:B2}` |
| 92 | 944 (944–947) | `O(q\omega+\omega k+q\omega+\omega …` | multi-line, 5 terms | §B Real-algebraic certificate | DISPLAY-UNNUMBERED | Long variable count spanning two lines; a computation, never cited. |

## 1. Currently numbered

Six blocks print a number. **None of them has a `\label`** (the file's 37 `\label`s are all on sections and tables), so no `\eqref` can reach any equation; every cross-reference in the text is hand-typed.

| Block | Printed as | How it is produced | Problem |
|---|---|---|---|
| L43–46 | (5a) | literal string `(5a)\quad` **inside** `\[ ... \]` | not an equation number: it typesets flush left against the formula, is not right-aligned, and cannot be referenced |
| L47–51 | (5b) | literal string `(5b)\quad` inside `\[ ... \]` | same |
| L205–207 | (5b)$_\lambda$ | literal string `(5b)_\lambda` inside `\[ ... \]` | same; and the content is a one-line restatement of (5b), so the tag is redundant |
| L559–564 | (R0) | `equation*` + `\tag{R0}` | `\tag` prints a number but creates no `\label`, so (R0) cannot be `\eqref`-ed |
| L921–924 | (B.1) | `equation*` + `\tag{B.1}` | same |
| L927–931 | (B.2) | `equation*` + `\tag{B.2}` | same; and the same equation also appears unnumbered at L276 |

## 2. Referenced but unnumbered

Blocks whose content the text points at, but which carry no number of their own.

**(a) Cited by a tag that the block does not carry**

| Block | Referred to as | Where |
|---|---|---|
| L276–278 | (B.2) / "the free-row equations" | L432 (constraint list), L614, L932, L936, L938, L970 |

**(b) Cited by a definite noun phrase**

| Block | Referred to as | Where |
|---|---|---|
| L300–303 | "the displayed disjunction in Lemma C" | L747 |
| L517–519 | "the $2\omega$-variable certificate" / "the certificate" — second appearance of the Gram certificate | L515, L522 |
| L667–671 | "use the identity" — second appearance of the rank identity at L199 | L665 |
| L764–768 | "Lemma D2 below" — restatement of the Lemma D2 identity at L351 | L347 |
| L793–798 | "the Cauchy–Binet kernel $K(\lambda,\mu)$" — restatement of L362 | L641, L844 |
| L801–803 | "the shifted identity above" — restatement of L383 | L395 |
| L741–746 | "Lemma C" / "the rank-consistency condition" — restatement of L289+L294 | L430, L437 |

**(c) The same identity displayed 2–3 times, never cited**

- L312–315, L727–731, L913–916 — the rank chain $\operatorname{rank}P(\lambda)=\operatorname{rank}((\lambda X-G)B)=\operatorname{rank}(\lambda X-G)$ appears three times (Lemma C, A.3, Appendix B).
- L368–371 / L786–790 and L374–376 / L793–798 — the Cauchy–Binet step and the assembled kernel are each displayed twice (Lemma D §6.3 and A.4).
- L199–202 / L667–671; L383–387 / L801–803; L336–338 / L759–761; L157–159 / L713–715 — four more body/appendix duplicate pairs.

## 3. Inline candidates

The 54 blocks classed INLINE, grouped by section. Line numbers are the block starts.

**Abstract (front matter)**

- L24–26 — `\kappa_{\rm obs}=r\operatorname{rank}[N\ AN],`

**§2.1 Input, output, and complexity conventions**

- L119–122 — `A,C,L_0\in\mathbb Q,\qquad L=[L_0;R]\in\mathbb …`

**§2.2 Observer compression**

- L145–147 — `K_0=\ker\begin{bmatrix}C\\ CA\end{bmatrix},\qquad …`
- L150–153 — `H=LN\in\mathbb R^{q\times k},\qquad H_A=LAN\in\mathbb …`

**§2.3 The free-row space**

- L157–159 — `(H_i,(H_A)_i)=r_i[N\ AN].`
- L162–165 — `\mathcal T=\operatorname{row}[N\ AN]\subseteq\mathbb …`

**§3 Lemma A: compression and pencil criterion**

- L174–176 — `\operatorname{row}H_A\subseteq\operatorname{row}H.`
- L179–181 — `H_A=FH.`
- L184–186 — `P(\lambda)=\lambda H-H_A`
- L191–193 — `\operatorname{rank}H_A=\operatorname{rank}H.`
- L212–214 — `\lambda H-H_A=(\lambda I-F)H .`

**§4 Lemma B: free-row parametrization**

- L222–224 — `\kappa_{\rm obs}=r d_0`
- L227–229 — `k\le d_0\le\kappa_{\rm obs}`

**§5.1 Pivot factorization**

- L245–247 — `X=H_{:,J}\in\mathbb R^{q\times\omega}`
- L250–252 — `H=XB,\qquad B\in\mathbb C^{\omega\times k},\qquad …`

**§5.2 The $G=FX$ substitution**

- L258–260 — `G=FX\in\mathbb R^{q\times\omega}.`
- L263–265 — `H_A=GB,\qquad P(\lambda)=(\lambda X-G)B.`

**§5.3 Parametric linear system**

- L271–273 — `X_iB=h_i^0,\qquad G_iB=g_i^0,`
- L281–283 — `M(X,G)b=c(X,G).`

**§5.4 Rank consistency**

- L289–291 — `\exists b:\ Mb=c`
- L294–297 — `\operatorname{rank}(MM^{\mathsf T}) …`

**§5.5 Spectral reduction**

- L318–320 — `\operatorname{rank}(\lambda X-G)=\omega\quad\forall\lam …`

**§6.1 Bezout degree bound**

- L325–327 — `\sum_i g_i f_i=1.`

**§6.2 Gram certificate**

- L336–338 — `B_{(i,j),t}=c_{i,t-j},`

**§7 Theorem 1: fixed observer order**

- L420–422 — `\mathcal L^{O(q^2)}`
- L443–445 — `N=2q\omega+2\omega\le2q^2+2q .`
- L448–450 — `(sD)^{O(N)}=\operatorname{poly}(n)^{O(q^2)}=\mathcal …`

**§8 Theorem 2: fixed effective dimension**

- L492–494 — `f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)`
- L497–499 — `\kappa_{\rm obs}=r\operatorname{rank}[N\ AN]`
- L509–511 — `G_H=H^{\mathsf T}H,\qquad G_S=H^{\mathsf …`
- L512–514 — `e_\omega(G_H)>0,\qquad e_{\omega+1}(G_S)=0,`
- L528–530 — `N=\kappa_{\rm obs}+2\omega=f(\kappa_{\rm obs})`
- L535–537 — `B(\log B)(\log\log B)(sD)^{O(N)}`
- L540–542 — `f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)`

**§8.1 The zero-free-row case: an exact polynomial-time pencil test**

- L571–573 — `N_{\rm var}=(2\omega-1)q\omega=O(q\omega^2)`
- L576–578 — `N_{\rm eq}=2\omega^3 .`
- L585–587 — `\deg S\le 2d\omega-d-1,`

**§9 Theorem 3 and the combined bound**

- L618–620 — `T\le\min\{\mathcal L^{O(q^2)},\ f(\kappa_{\rm …`

**§A.1 Matrix-to-subspace bridge for Lemma A**

- L660–662 — `K_0^{\perp}=\mathcal J`
- L688–690 — `(LA-FL)N=0.`

**§A.2 Lemma B: free-row parametrization**

- L713–715 — `(H_i,(H_A)_i)=r_i[N\ AN].`

**§A.4 Lemma D: Bezout, Gram certificate, Cauchy–Binet**

- L752–754 — `1=\sum_i (u a_i+v b_i) f_i,`
- L759–761 — `B_{(i,j),t}=c_{i,t-j},`

**§A.5 Complexity estimates**

- L809–811 — `B(\log B)(\log\log B)(sD)^{O(N)},`

**§A.5 Complexity estimates › Fixed $q$**

- L826–828 — `N=q\omega+q\omega+2\omega=2q\omega+2\omega\le2q^2+2q .`
- L831–833 — `(sD)^{O(N)}=\operatorname{poly}(n)^{O(q^2)}=\mathcal …`
- L836–838 — `\mathcal L^{O(q^2)}`

**§A.5 Complexity estimates › Fixed $\kappa_{\rm obs}$**

- L848–850 — `N=\kappa_{\rm obs}+2\omega=f(\kappa_{\rm obs})`
- L853–855 — `f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)`

**§B Real-algebraic certificate**

- L875–877 — `Q(\lambda)=\lambda X-G`
- L882–884 — `S(\lambda)Q(\lambda)=I_\omega.`
- L887–889 — `S_I Q=f_I I_\omega,`
- L903–905 — `H=XB,\qquad H_A=GB,\qquad UX=I_\omega,\qquad …`
- L908–910 — `S(\lambda)(\lambda X-G)=I_\omega,`

Machine-readable start lines (for a rewrite script):

```
INLINE_START_LINES = [24, 119, 145, 150, 157, 162, 174, 179, 184, 191, 212, 222, 227, 245, 250, 258, 263, 271, 281, 289, 294, 318, 325, 336, 420, 443, 448, 492, 497, 509, 512, 528, 535, 540, 571, 576, 585, 618, 660, 688, 713, 752, 759, 809, 826, 831, 836, 848, 853, 875, 882, 887, 903, 908]
# spans: 24-26, 119-122, 145-147, 150-153, 157-159, 162-165, 174-176, 179-181, 184-186, 191-193, 212-214, 222-224, 227-229, 245-247, 250-252, 258-260, 263-265, 271-273, 281-283, 289-291, 294-297, 318-320, 325-327, 336-338, 420-422, 443-445, 448-450, 492-494, 497-499, 509-511, 512-514, 528-530, 535-537, 540-542, 571-573, 576-578, 585-587, 618-620, 660-662, 688-690, 713-715, 752-754, 759-761, 809-811, 826-828, 831-833, 836-838, 848-850, 853-855, 875-877, 882-884, 887-889, 903-905, 908-910
```

## Counts

| Class | Blocks | Share |
|---|---:|---:|
| INLINE | 54 | 59% |
| DISPLAY-UNNUMBERED | 28 | 30% |
| DISPLAY-NUMBERED | 10 | 11% |
| **Total** | **92** | 100% |

Distribution by section (blocks per section):

| Section | Blocks |
|---|---:|
| Abstract | 1 |
| §1 | 3 |
| §2 | 7 |
| §3 | 7 |
| §4 | 2 |
| §5 | 12 |
| §6 | 8 |
| §7 | 3 |
| §8 | 12 |
| §9 | 1 |
| §10 | 0 |
| §A | 26 |
| §B | 10 |
| §C | 0 |

Density: §5 (Lemma C) packs 12 displays into 80 lines of source (L241–320), and Appendix A carries 26.

