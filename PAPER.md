# A sharp Mahler measure bound for integer polynomials with at most five nonzero terms

**Xuchen Zhang** · 22 December 2026 · Unreviewed computational preprint

**Abstract.** We give a proof that every integral polynomial with at most five nonzero terms and Mahler measure greater than one has measure at least Lehmer's number. We allow arbitrary degrees, coefficient heights, multiplicities and numbers of roots outside the unit circle. A divisibility argument and a uniform oscillatory integral estimate reduce the proof to 20,288 finite checks. We also give a spacing restriction for six terms and verify the sharp bound for six terms through reduced degree 36. The equality examples occur in earlier work. The general strong Lehmer problem remains unresolved.

**Disclosure.** AI systems led the mathematical derivations, programming, verification and drafting. This work has not undergone peer review or formal proof verification. No claim of priority is made.

## 1. Statement

For $P(X)=c\prod_i(X-\alpha_i)\ne0$, put $M(P)=|c|\prod_i\max(1,|\alpha_i|)$ and $m(P)=\log M(P)$. Count roots with multiplicity. Put
$$
L=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1,\qquad \lambda=M(L).
$$
The **reduced degree** of a polynomial with at least two terms is the difference of its largest and smallest exponents divided by the gcd of all exponent differences.

**Theorem 1.** Let $0\ne P\in\mathbb Z[X]$ have at most five nonzero terms. Then $M(P)=1$ or $M(P)\ge\lambda>1$. Equality with $\lambda$ holds precisely for
$$
P(X)=\epsilon X^r F(\eta X^h),\qquad
\epsilon,\eta\in\{1,-1\},\quad r,h\in\mathbb Z,\quad r\ge0,\quad h\ge1,
$$
where
$$
F=X^{12}-X^7-X^6-X^5+1\quad\text{or}\quad F=X^{14}-X^{11}-X^7-X^3+1.
$$
These are respectively $L\Phi_6$ and $L\Phi_{10}$, where $\Phi_j$ is cyclotomic. The sign inside $F$ is allowed even for even $h$.

**Proposition 2.** For exactly six terms of reduced degree at most 36 the same alternative holds. Use the same equality convention with
$$
F=X^d+e-(X^{d-j}+eX^j)-(X^{d-k}+eX^k)
$$
and the following $(d,j,k,e)$.

~~~text
(11,2,3,-1)   (13,1,5,-1)   (17,2,5,-1)   (17,6,7,1)    (18,3,4,-1)
(18,5,7,1)    (19,5,6,1)    (20,4,7,1)    (21,3,10,1)   (24,3,5,-1)
(25,2,11,1)   (25,3,7,1)    (27,2,7,-1)   (35,1,13,1)   (36,1,11,-1)
~~~

The cutoff includes all fifteen examples in the list. It is a finite verification range and imposes no upper bound on where additional examples might occur.

**Context.** The length of an integral polynomial is the sum of the absolute values of its coefficients. Its house is the largest root modulus. Salma El-Serafy and James McKee [1, Section 3 and Table 3] already give the equality examples up to sign changes and discuss uniqueness in the primitive reciprocal length-five case. Their enumeration for length five imposes a house cutoff, and their Theorem 2.3 concerns cyclotomic shortness six with a house cutoff and a measure ceiling. McKee and Smyth [2] classify length-five Salem polynomials and treat length six. Theorem 1 counts nonzero terms, allows length greater than five and makes no house or Salem assumption. Dobrowolski [3] gives degree-independent lower bounds in terms of the number of monomials. We do not claim the finite degree range in Proposition 2 as a computational record.

## 2. Reduction

We use the rational bound $R=1176281/10^6$. Indeed,
$$L=X^5 Q(X+X^{-1}),\qquad Q(T)=T^5+T^4-5T^3-5T^2+4T+3.$$
The signs of $Q$ alternate at $-2,-3/2,-1,0,2,9/4$. Hence four roots are in $(-2,2)$ and one exceeds 2. The single outside root of $L$ is positive. Since $L(1)<0<L(R)$ we have $1<\lambda<R<1+1/6+1/72<\exp(1/6)$.

Multiplicativity follows from the definition. A monomial factor, an overall sign, and substitution by $\pm X^h$ preserve the measure. Remove zero roots and divide the remaining exponents by their gcd when there are at least two terms. Assume $M(P)\le\lambda$. Both end coefficients have absolute value at most $M(P)$, so after a sign change the leading coefficient is 1 and the constant is $e=\pm1$. Every monic irreducible factor has measure at most $\lambda$. Smyth's theorem [4] for nonreciprocal algebraic integers gives the larger bound $\theta>1.324$, the real root of $T^3-T-1$, when a root's inverse is not conjugate to it. Consequently $P(X)=eX^dP(1/X)$ in degree $d$. We keep all factors because removing a factor can increase the number of terms.

For $s+1$ terms, Akhtari and Vaaler [5, Theorem 1.1] bound the coefficient of index $i$ in order of increasing exponent, starting at zero, by $\binom{s}{i}M(P)$ in absolute value. One and two terms now have measure 1. For three terms a middle term forces $e=1$, giving $X^{2n}+bX^n+1$ with $|b|\le2$, again of measure 1. Four and five terms respectively give
$$
X^N+a X^{N-j}+eaX^j+e,\quad 0<2j<N,\quad (N,j)=1,\quad 1\le |a|\le3,
$$
$$
X^{2n}+aX^{n+k}+bX^n+aX^{n-k}+1,\quad
0<k<n,\quad (n,k)=1,\quad 1\le|a|\le4,\quad 1\le|b|\le7.
$$
Here $(u,v)$ denotes the gcd.

## 3. Divisibility at the roots

For a monic integral polynomial $D$ and $U=X^s\pm1$ with $s$ a positive integer, remove from $D$ every root shared with $U$, with its full multiplicity in $D$. The remaining polynomial $H$ is monic integral by Galois invariance and $M(H)=M(D)$. Write $h=\deg H$. If $U(\alpha)$ is divisible by the integer $q>0$ in the ring of algebraic integers for every root of $H$, then
$$
q^h\le\left|\prod_{H(\alpha)=0}U(\alpha)\right|\le2^hM(D)^s.
$$
The product divided by $q^h$ is a nonzero rational algebraic integer, and the upper bound follows factor by factor.

### Four terms with $N\ge12$

For $|a|=1$ the polynomial is $(X^j+a)(X^{N-j}+ea)$. For $|a|=3$ take $U=X^N+e$ and $q=3$. For $|a|=2$ take $U=X^{2N}-1$ and $q=4$, since both $\alpha^N\pm e$ are divisible by 2 at any root.

A common root with $\zeta^N=-e$ satisfies $\zeta^{2j}=1$, hence $\zeta=\pm1$. If multiple it would give $N=|a|(N-2j)$ by differentiation, implying $N\mid2|a|$, impossible. In the second case $\zeta^N=e$ can also occur. Then $\zeta^j+\zeta^{-j}=-2/a=\pm1$, giving at most two roots since the two powers determine $\zeta$. They are simple since the imaginary part of $\zeta P'(\zeta)/e$ is $a(2j-N)\Im(\zeta^j)\ne0$. Thus $h\ge N-4$. The lower bounds on $m(P)$ are respectively $(h/N)\log(3/2)$ and $(h/(2N))\log2$, both exceeding $1/6$. We use $\log(3/2)>2/5$ and $\log2>2/3$, from $\log((1+x)/(1-x))>2x$ for $0<x<1$.

### Five terms with $n\ge25$ and $|a|\ge2$

At each root set $y=\alpha^n$. For a prime $p\mid a$, we have $y^2+by+1\equiv0$ modulo $p$ in the algebraic integers. Use the following choices.

| Condition | $U$ | $q$ | Maximum number of values of $\zeta^n$ for common roots |
|---|---|---:|---:|
| $a,b$ even | $X^{4n}-1$ | 4 | 4 |
| $a$ even, $b$ odd | $X^{6n}-1$ | 4 | 6 |
| $a=\pm3$, $3\mid b$ | $X^{2n}+1$ | 3 | 2 |
| $a=\pm3$, $b\equiv u=\pm1\bmod 3$ | $X^{3n}-u$ | 3 | 3 |

In the first two rows $y^2$ or $y^3$ is 1 modulo 2, so both factors in a difference of squares are divisible by 2. In the last row $(y-u)^2\equiv0\bmod3$, so $y^3\equiv u\bmod3$.

For any candidate $w=\zeta^n$, $w+w^{-1}$ is integral. Then $v=\zeta^k$ satisfies $v+v^{-1}=-(b+w+w^{-1})/a$, a rational algebraic integer in $[-2,2]$. Each pair determines at most one $\zeta$. A multiple root $\zeta=\exp(it)$ gives
$n\sin(nt)=-ak\sin(kt)$ by differentiating $2\cos(nt)+2a\cos(kt)+b$. Both sine magnitudes lie in $\{0,\sqrt3/2,1\}$. If nonzero their rational ratio forces equality and $n=|a|k$, contrary to coprimality and $n\ge25$. If both vanish there is just one $v$ for that $w$, and vanishing of the second derivative would imply $n^2=|a|k^2$, equally impossible. Thus each $w$ costs at most two roots with multiplicity, giving $h\ge2n-12\ge(19/25)2n$. The first two rows give $m(P)\ge(19/25)(\log2)/3>1/6$ and the last two give $m(P)\ge(19/25)(2/3)\log(3/2)>1/6$.

## 4. Five terms with $n\ge25$ and $a=\pm1$

Write $\sigma=\operatorname{sgn}(b)$, $c=|b|/2$, $H(t)=c+\cos t$ and $\eta=(-\sigma/a)^n\sigma^k$. Split $[0,2\pi]$ into $E=\{H\le1\}$ and its complement $B$. Define $\phi=\arccos H$ on $E$ and $g=\operatorname{arcosh}H$ on $B$. Since $H\ge-1/2$ these are real. We have
$$
\begin{aligned}
m(P)={}&\frac1{2\pi}\int_B g(t)\,dt\\
&+\frac1{2\pi n}\sum_{\pm}\int_E\log|1-\eta\exp(i(n\phi(t)\pm kt))|\,dt\\
&+\frac1{\pi n}\int_B\log|1-\eta\exp(-ng(t)+ikt)|\,dt .
\end{aligned}
$$

To see this, apply Jensen's formula to $2\cos(ns)+2a\cos(ks)+b$. For $ns=t\bmod 2\pi$ the $n$ values $z=\exp(iks)$ run through $z^n=\exp(ikt)$ by coprimality. Choose $w+w^{-1}=-(b+2\cos t)/a$. The absolute product on the branches is
$|(\exp(ikt)-w^n)(\exp(ikt)-w^{-n})|$ by factoring in $z$. When $b<0$ shift $t$ by $\pi$. Now $w$ may be taken as $-\sigma/a$ times $\exp(i\phi)$ or $\exp(-g)$, and the shift contributes $\sigma^k$ to $\exp(ikt)$. Taking logarithms and extracting $ng$ on $B$ gives the identity. Zeros contribute integrable logarithmic singularities.

**Main term.** For $0\le t\le1$, $H(t)\ge1+(1-t^2)/2$. The series for $\cosh(24/25)$ is less than $3/2$ by bounding terms from degree four onward by a geometric series of ratio $1/30$. Thus $\cosh(24v/25)\le1+v^2/2$ for $0\le v\le1$. Symmetry shows that the first integral including its multiplier is at least
$$\frac{24}{25\pi}\int_0^1\sqrt{1-t^2}\,dt=6/25.$$

**Decaying term.** Let $t_0=\sup(B\cap[0,\pi])$. For $0\le t\le t_0$,
$$
H(t)-1\ge\cos t-\cos t_0\ge2\sin^2((t_0-t)/2)\ge2(t_0-t)^2/\pi^2.
$$
Hence $g(t)\ge2\operatorname{arsinh}((t_0-t)/\pi)\ge(t_0-t)/\pi$ on this part of $B$. Bound the logarithm below by $\log(1-\exp(-ng))$. Symmetry and $\int_0^\infty-\log(1-\exp(-v))\,dv=\sum_{j\ge1}j^{-2}\le2$ bound the third contribution below by $-4/n^2$.

**Oscillatory term.** When $c\ge2$, $E$ has measure zero. Otherwise $c\in\{1/2,1,3/2\}$ and $E$ is one interval. In its interior,
$$
-\phi''(t)=\frac{c(1+\cos^2t+c\cos t)}{(1-H(t)^2)^{3/2}}
\ge c(1-c^2/4)\ge15/32.
$$
If $f''$ has constant sign and $|f''|\ge D>0$, then $|\int \exp(if(t))\,dt|\le4\sqrt{2/D}$ on any interval. The region $|f'|\le r$ has length at most $2r/D$. On each side integration by parts and monotonicity of $1/f'$ give $2/r$. Set $r=\sqrt{2D}$ and use truncation at singular endpoints.

Replace $\eta$ in the second contribution by $\rho\eta$ for $0<\rho<1$. Expand $\log|1-z|=-\Re\sum_{j\ge1}z^j/j$, uniformly for this fixed $\rho$. Apply the estimate to $j(n\phi\pm kt)$ and use $\sum j^{-3/2}\le3$. Each logarithm is bounded above by $\log 2$, so Fatou's lemma applied to its difference from this upper bound gives a limiting integral at least the limsup of the regularized integrals. Thus the second contribution is at least
$$
-\frac{12\sqrt{2/(15/32)}}{\pi n^{3/2}}>-\frac{25}{3n^{3/2}}.
$$
Together the estimates give $m(P)>6/25-4/625-1/15=313/1875>1/6$.

## 5. Finite verification

The remaining four-term cases have $3\le N\le11$ and the five-term cases have $2\le n\le24$. For Proposition 2, Section 2 gives
$$
P=X^d+e+a(X^{d-j}+eX^j)+b(X^{d-k}+eX^k),
$$
where $0<2j<2k<d\le36$, $\gcd(d,j,k)=1$, $e=\pm1$, $1\le |a|\le5$ and $1\le |b|\le11$. The involution $P(X)\mapsto(-1)^dP(-X)$ changes exactly the signs in $(e,a,b)$ corresponding to odd entries in $(d,j,k)$. At least one entry is odd. Require the first such coefficient to be positive to take one representative per orbit. The four- and five-term loops retain both signs.

The accompanying [program](verify.py) uses exact integers. For a monic $D$ of degree $d$ put
$$G(D)(X)=(-1)^dD(\sqrt X)D(-\sqrt X).$$
Its roots are the squares of those of $D$, preserving multiplicities. The implementation convolves each parity separately, since the opposite parities cancel. For $D_r=G^r(D)$ we have $M(D_r)=M(D)^{2^r}$. Every coefficient satisfies $|[X^i]D_r|\le\binom di M(D_r)$ by elementary symmetric functions. Exceeding $\lfloor\binom di R^{2^r}\rfloor$ proves $M(D)>R$. Repetition between distinct rounds proves $M(D)=1$. These root-squaring methods have a long history, including [6].

For equality, divide $D$ or its monic sign transform by $L$ exactly. Accept only when the remainder vanishes and the quotient has a repetition certificate. The algorithm raises an error on any unresolved case. It checks the set of equality representatives divisible by $L$ against Section 1. The counts are

| Terms | Measure 1 | Measure $\lambda$ | Measure $>R$ | Total |
|---:|---:|---:|---:|---:|
| 4 | 86 | 0 | 154 | 240 |
| 5 | 20 | 4 | 20,024 | 20,048 |
| 6 | 898 | 15 | 311,487 | 312,400 |

The four signed five-term equalities form two orbits. All other admissible cases in Sections 3 and 4 have measure 1 or logarithmic measure greater than $1/6$. Reversing the normalization proves Theorem 1 and Proposition 2.


## 6. A necessary condition in arbitrary six-term degree

**Proposition 3.** Take a normalized six-term polynomial as in Section 5, dropping the constraint $d\le36$. If $1<M(P)\le\lambda$, select one exponent from each pair $\{0,d\}$, $\{j,d-j\}$, $\{k,d-k\}$. Write the chosen exponents as $d_0<d_1<d_2$. For every such choice,
$$\gcd(d_1-d_0,d_2-d_1)\le36.$$

We give the analytic estimate used here in full to make its hypotheses explicit. Use $M$ for rational functions by taking the ratio of numerator and denominator measures, with $M(0)=0$.

**Compression estimate.** For a diagonal matrix $D=\operatorname{diag}(\alpha_i)$ of size $s$ and two $s\times k$ matrices $U,V$ with orthonormal columns,
$$
M(\det(U^*(zI-D)V))\le\prod_i\max(1,|\alpha_i|).
$$
For a nonvanishing determinant polynomial one may simultaneously make $U^*V$ and $U^*DV$ upper triangular by left and right unitary transformations. Indeed choose a nonzero vector whose two images are dependent by taking a kernel vector at a finite determinant root, or a kernel vector of the leading matrix for a nonzero constant determinant. Both images cannot vanish. Extend this direction and its image line to orthonormal bases and repeat on the smaller diagonal block. The transformations are absorbed into $U,V$. The case of an identically zero determinant is immediate.

Let $a_i,b_i$ be the resulting diagonal entries. The measure is $\prod_i\max(|a_i|,|b_i|)$ with $|a_i|\le1$. For $J=\{i:|b_i|>|a_i|\}$, the product of the $|b_i|$ on $J$ is $|\det(U_J^*DV_J)|$, using the indicated columns. Cauchy–Binet and Cauchy–Schwarz bound this by $\max_{|I|=|J|}\prod_{i\in I}|\alpha_i|$, since the squared minors of either column frame sum to 1.

Consequently
$$M\left(\sum_i\gamma_i\frac z{z-\alpha_i}\right)\le\sum_i|\gamma_i|.$$
Indeed for $G=\sum_i|\gamma_i|>0$ choose unit vectors $u,v$ with $\overline{u_i}v_i=\gamma_i/G$ and $|u_i|=|v_i|=\sqrt{|\gamma_i|/G}$. The numerator $u^*\operatorname{adj}(zI-D)v$ equals, up to a unit scalar, the complementary determinant $\det(V^*(zI-D)U)$ for orthonormal frames of $u^\perp,v^\perp$ respectively. This follows by applying the cofactor formula to the matrix in the completed bases with first vectors $v$ on the left and $u$ on the right. Apply the estimate and divide by $\det(zI-D)$. In particular $M(zR'/R)$ for a nonzero rational function $R$ is bounded by the sum of the absolute orders at its finite zeros and poles.

**Application.** Factor off $z^{d_0}$ as a Laurent monomial. With $N=\gcd(d_1-d_0,d_2-d_1)$, the three selected terms and their partners give
$$
A(z^N)+e z^\ell B(z^N),\qquad
A=A_0+A_b X^b+A_a X^a,\quad B=X^a A(1/X),\quad \ell=d-d_2-d_0.
$$
Here $a=(d_2-d_0)/N$, $b=(d_1-d_0)/N$ and the three coefficients are nonzero integers. If $\ell<0$, exchange $A,B$ and remove a unit and a monomial to use $-\ell$. We have $(N,\ell)=1$ since any common divisor divides all six exponent differences.

Since the two extreme selected exponents come from distinct pairs, $d_0+d_2\ne d$, so after the exchange we have $\ell>0$. If $A,B$ are proportional, comparison of supports gives $a=2b$ and comparison of the middle coefficients gives $A=B$. Thus the product is $A(z^N)(1+e z^\ell)$ and has measure $M(A)$. This is at least 2 if $|A_a|\ge2$. For unit end coefficients, reduction to a quadratic gives measure 1 when $|A_b|\le2$ and at least $(3+\sqrt5)/2$ otherwise. We may therefore assume nonproportionality.

Put
$$
S=A^N-(-e)^N X^\ell B^N,\qquad W=\ell AB+NX(AB'-A'B).
$$
Multiplying the polynomial over all $N$ branches of $z^N=X$ gives $S$ by coprimality, hence $M(S)=M(P)^N$ by Jensen's formula. The function $X^\ell(B/A)^N$ is nonconstant, so $W\ne0$. Applying the logarithmic derivative bound to $S/A^N$ gives
$$
\frac{M(B)^{N-1}M(W)}{M(S)M(A)}
=M\left(\frac{XS'}S-N\frac{XA'}A\right)\le\ell+2aN.
$$
In particular $M(P)^N\ge M(A)^{N-2} M(W)/(\ell+2aN)$.

Set $c=a-b$. If $b\ne c$, the possible exponents of $W$ are $0,b,c,a,2a-b,2a-c,2a$. The coefficients at $b,c$ are $A_b A_a(\ell-bN)$ and $A_0 A_b(\ell+cN)$. Their absolute values sum to at least $aN$, and at most $(6+15)M(W)$ by [5] applied in increasing order. Missing terms only reduce the applicable bounds. Also $\ell\le|A_0 A_a|\ell\le M(W)$. Hence $\ell+2aN\le43M(W)$. If $b=c$, the coefficient at $b$ is
$$A_b((A_a+A_0)\ell+(A_0-A_a)bN).$$
There are at most five terms and $A_a\ne A_0$. Thus $bN\le4M(W)+(|A_a|+|A_0|)\ell\le6M(W)$ and $\ell+2aN\le25M(W)$.

Finally $M(A)\ge\theta$ by [4] if both end coefficients are units, since some irreducible factor must fail reciprocity up to sign. Otherwise $M(A)\ge2$. For $N\ge37$, the rational comparison $1.324^{35}>43 R^{37}$ and $1.324>R$ force $M(P)>R$, proving Proposition 3. This restricts spacings but leaves unbounded reduced degrees. No general six-term classification follows from this argument.

## References

1. S. El-Serafy and J. McKee, [Small Mahler measures with bounds on the house and shortness](https://doi.org/10.4153/S0008439524000900), Canadian Mathematical Bulletin 68 (2025), 603–619.
2. J. McKee and C. Smyth, [Short Salem polynomials](https://arxiv.org/abs/2605.19013v1), preprint (2026).
3. E. Dobrowolski, [Mahler’s measure of a polynomial in terms of the number of its monomials](https://www.impan.pl/shop/publication/transaction/download/product/83526), Acta Arithmetica 123 (2006).
4. C. J. Smyth, [On the product of the conjugates outside the unit circle of an algebraic integer](https://academic.oup.com/blms/article-abstract/3/2/169/443310), Bulletin of the London Mathematical Society 3 (1971), 169–175. See also [the author’s survey](https://arxiv.org/abs/math/0701397), Section 5.1.
5. S. Akhtari and J. D. Vaaler, [Lower bounds for Mahler measure that depend on the number of monomials](https://arxiv.org/abs/1810.12413), Theorem 1.1.
6. M. J. Mossinghoff, [Polynomials with small Mahler measure](https://doi.org/10.1090/S0025-5718-98-01006-0), Mathematics of Computation 67 (1998), 1697–1705.

© 2026 Xuchen Zhang. The text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
