# A two-bath bound on output power

Let \(j=Q_h/\tau>0\) be the mean heat drawn from the hot bath and \(P=W/\tau=\eta j>0\) the mean work output. Use positive heats into the engine and dimensionless entropy in units of \(k_B\), so \(\beta_b=1/(k_BT_b)\). With \(\delta=\eta_C-\eta\), the two-bath cycle balance is

\[
 j_h=j,\qquad j_c=-(1-\eta)j,\qquad
 \sigma:=\Sigma/\tau=-\beta_h j_h-\beta_c j_c=\beta_c\delta j .
 \tag{1}
\]

These are averages over the **entire** period, including work strokes and intervals of zero bath activity. They also apply per unit time in a stationary autonomous engine with an entropy-free work port. Extra heat baths, consumed nonthermal resources, secular growth of the engine entropy or an entropy-carrying output require their own balance terms. For a finite transient the system entropy and energy boundary terms must be included before using (1).

Suppose \(R_b\) counts the average number of heat jumps per unit time in either direction at bath \(b\); a forward/reverse pair is counted once with both intensities. Put \(R=R_h+R_c\). If the heat packet of each jump has magnitude at most \(q_b>0\), define \(B=1/q_h+(1-\eta)/q_c\). Then

\[
 \boxed{\quad P\le\frac{\eta R}{B}
 \tanh\!\left(\frac{\beta_c\delta}{2B}\right).\quad} \tag{2}
\]

With a common cap \(Q\), this is \(P\le\eta RQ(2-\eta)^{-1}
\tanh[\beta_c Q\delta/(2(2-\eta))]\). The two factors express the finite number of heat packets and the entropy cost of keeping a net imbalance between their two directions. An energy-weighted version applies even without a prescribed cap.

The proof uses the activity–entropy trade-off for heat currents. Earlier work established the linear power–efficiency bound and the hyperbolic-tangent version for cyclic quantum heat engines. In particular Menczel, Flindt and Brandner also optimize a linear combination of heat currents in their equation (53). We give the two-bath reduction explicitly to identify the resources whose scaling is relevant in PC-394. [Shiraishi, Saito and Tasaki](https://arxiv.org/abs/1605.00356) · [Menczel, Flindt and Brandner, equations 43 and 45–53](https://arxiv.org/pdf/2005.12231)

## Microscopic fluxes, coherence and degeneracies

Choose one orientation for every paired transition of a continuous-time classical Markov engine. At a given time let \(q\) denote the signed energy received from the bath on the forward jump, \(f,b\) the forward and backward probability fluxes including occupation probabilities, and \(r=f+b,\ u=(f-b)/r\). Terms with \(r=0\) may be omitted. For local detailed balance, the contribution to heat is \(q(f-b)\) and to the combination of system entropy change and bath entropy flow it is \((f-b)\log(f/b)\).

For a finite-dimensional Davies generator this same identity holds for the **mean** currents at any time, including in the presence of coherences. For each bath choose jump pairs with \([H_{\rm en},L]=qL\), \(L_{\rm r}=e^{\beta q/2}L^\dagger\), where \(H_{\rm en}\) is the thermodynamic reference Hamiltonian. This is the KMS pairing in an energy-resolved jump representation. For an instantaneous Davies generator the operators, eigenvalues, and gaps can depend on time. Let \(\rho=\sum_n p_n|n\rangle\langle n|\) denote the spectral decomposition of the **state** at that time. In the sums assign to every ordered matrix element of the chosen forward operator the fluxes

\[
 f_{mn}=p_n|\langle m|L|n\rangle|^2,\qquad
 b_{mn}=p_m|\langle n|L_{\rm r}|m\rangle|^2.
\]

Their ratio is \(e^{-\beta q}p_n/p_m\). Direct evaluation of \(-\operatorname{Tr}\dot\rho\log\rho\) for the two dissipators gives \(\sum_{mn}(f_{mn}-b_{mn})\log(p_n/p_m)\). Hamiltonian evolution has zero contribution. The commutator with \(H_{\rm en}\) gives \(\operatorname{Tr}H_{\rm en}\mathcal D[L]\rho=q\operatorname{Tr}L^\dagger L\rho\), with the opposite sign for its reverse. The heat at this pair is thus \(q\sum_{mn}(f_{mn}-b_{mn})\) even if \(\rho\) and \(H_{\rm en}\) fail to commute. Their combined entropy production is exactly

\[
 \sum_{mn}(f_{mn}-b_{mn})\log(f_{mn}/b_{mn}).
 \tag{3}
\]

Changing the basis within a degenerate \(\rho\)-eigenspace leaves each sum over its block unchanged because the flux ratio in each pair of blocks is fixed. Energy degeneracies are absorbed into the energy projectors, including coherent amplitudes within one jump. Zero-heat jumps may be omitted from \(R\) and from the entropy sum used for a lower bound, since (3) is nonnegative pairwise. The positive-flux formula is understood by limits at zero probabilities. One can regularize a singular initial state by a full-rank admixture before integrating, keeping the endpoint entropy term, and then use continuity of the finite-time heats, weighted activity and endpoint entropy. This argument uses a finite system at each \(N\).

In the following sums \(f,b,r,u\) refer either to the classical fluxes or to these quantum matrix elements. The weighting exactly recovers the ordinary bath jump traffic \(\sum_k\operatorname{Tr}L_k^\dagger L_k\rho\). The argument is a bound within thermodynamically consistent heat-jump models. A nonsecular or strongly coupled model must separately justify an appropriate heat/entropy decomposition to apply it.

## Weighted bound and packet caps

Use angular brackets for the average \(\tau^{-1}\int_0^\tau dt\) of each indicated sum. Define the **second heat moments per unit time**

\[
 K_b=\Big\langle\sum_{e\in b}r_e q_e^2\Big\rangle,\qquad
 G=\frac1{K_h}+\frac{(1-\eta)^2}{K_c}.
\]

If either moment vanishes there can be no positive engine power in (1). Cauchy–Schwarz in each bath, including the time variable, gives \(j_b^2\le K_b\langle\sum_{e\in b}r_e u_e^2\rangle\). Hence \(j^2G\le\langle\sum_e r_e u_e^2\rangle\le R\). Also

\[
 (f-b)\log(f/b)=2r\,\phi(u^2),\qquad
 \phi(s)=\sqrt{s}\operatorname{atanh}\sqrt{s}.
\]

The positive power series \(\phi(s)=\sum_{k\ge1}s^k/(2k-1)\) proves monotonicity and convexity on \([0,1)\). Jensen with probability weights \(r_e\,dt/(\tau R)\) and (1) gives

\[
 \beta_c\delta j=\sigma\ \ge\
 2R\,\phi(j^2G/R).
\]

After division by \(j>0\), one obtains the energy-weighted result

\[
 P\le \eta\sqrt{\frac R G}\,
 \tanh\!\left(\frac{\beta_c\delta}{2\sqrt{RG}}\right)
 \ \le\ \frac{\eta\beta_c\delta}{2G}. \tag{4}
\]

With packet caps, \(K_b\le R_b q_b^2\). Cauchy–Schwarz gives \(RG\ge(1/q_h+(1-\eta)/q_c)^2\); substituting this inequality in both decreasing factors of (4) proves (2). If the bath-resolved rates \(R_b\) are available, applying Jensen separately at each bath gives the further implicit constraint

\[
 \beta_c\delta\ \ge\ 2\sum_{b=h,c} c_b\operatorname{atanh}(j c_b/R_b),
 \qquad (c_h,c_c)=(1/q_h,(1-\eta)/q_c).
\]

Here \(j c_b<R_b\) is necessary at finite entropy for an engine. The implicit version retains the cost of unevenly allocating a fixed total bath activity.

For fixed positive temperatures the common-cap form of (2) implies
\(P_N/N=O[(R_N Q_N/N)\min(1,\beta_c Q_N\delta_N)]\).
In particular, positive limiting intensive power needs both \(R_NQ_N/N\) and \(R_N Q_N^2\delta_N/N\) bounded away from zero. The weighted version requires each bath heat moment of order at least \(N/\delta_N\) under the same hypothesis. Upper resource allowances certify an impossibility when too small. Positive power for a specified family requires checking its dynamics. Equality in the Jensen step demands a common magnitude of the microscopic imbalance on the traffic carrying entropy. Bath-wise Cauchy–Schwarz requires those imbalances to align with the heat increments, with the appropriate bath sign.

## From local couplings to the second heat moment

There is a useful sufficient condition for \(K_b=O(N)\) that avoids a bound on every possible Bohr gap. Suppose the bath couples through microscopic operators \(S_\alpha\). For each \(H_{\rm en}=\sum_E E\Pi_E\) set

\[
 S_{\alpha,\omega}=\sum_{E'-E=\omega}\Pi_{E'} S_\alpha\Pi_E .
\]

Here \(\omega\) is in energy units; use \(\hbar\omega\) for angular frequencies. Suppose the positive Davies rate matrix at each signed gap has operator norm at most a common \(\Gamma_b\). For scalar rates this is a uniform upper bound on the rates. The list includes both signed directions of a physical coupling (for example via Hermitian \(S_\alpha\)). Diagonalizing the rate matrices or bounding their quadratic forms then gives

\[
 K_b\le
 \left\langle \Gamma_b\sum_\alpha\sum_\omega
 \omega^2\operatorname{Tr}\rho S_{\alpha,\omega}^\dagger S_{\alpha,\omega}
 \right\rangle
 \le
 \left\langle\Gamma_b\sum_\alpha \|[H_{\rm en},S_\alpha]\|_\infty^2\right\rangle .
 \tag{5}
\]

Indeed the \(\omega\)-weighted component is the \(\omega\)-component of the commutator. Summing its squared products equals the energy-block pinching

\[
 \sum_\omega \omega^2 S_{\alpha,\omega}^\dagger S_{\alpha,\omega}
 =\sum_E \Pi_E[H_{\rm en},S_\alpha]^\dagger[H_{\rm en},S_\alpha]\Pi_E .
\]

To see this, expand both products with the energy projectors. For fixed \(\omega\) the product of adjacent intermediate projectors forces the two final energies to coincide and therefore their initial energies to coincide as well. Pinching is a positive unital contraction on positive operators. Omitting \(\omega^2\) by the same calculation bounds \(R_b\) by \(\langle\Gamma_b\sum_\alpha\|S_\alpha\|_\infty^2\rangle\). No estimate here uses the number of distinct Bohr frequencies.

For \(H_{\rm en}=\sum_X h_X\) with \(\sup_i\sum_{X\ni i}\|h_X\|_\infty\le J_0\), any coupling with support \(Y_\alpha\) satisfies \(\|[H_{\rm en},S_\alpha]\|_\infty\le 2J_0|Y_\alpha|\|S_\alpha\|_\infty\). Uniformly bounded local contacts, \(O(N)\) channels, and bounded bath rate-matrix norm thus give \(K_b=O(N)\). Equation (4) forces \(P_N/N=O(\delta_N)\), even with growing energy degeneracies and matrix elements spanning many different gaps. The same conclusion follows from any direct verification of (5). Correlated baths whose rate-matrix norm grows, collective \(S_\alpha\), or an unbounded weighted interaction sum require their actual scaling in (5). The bare spectral bound \(\|H_{\rm en}\|=O(N)\) alone controls none of those three resources.

## An elementary saturation check

Take a two-level Otto cycle with positive gaps \(q_h,q_c\), \(q_c=(1-\eta)q_h\), equal contact durations, and instantaneous diagonal work quenches. Write \(s_b=e^{-\beta_b q_b}\) and \(F=\log(s_h/s_c)=\beta_c q_h\delta>0\). Choose downward rates \(1,e^{F/2}\) in hot and cold contact and upward rates \(s_h,e^{F/2}s_c\). As the contact durations tend jointly to zero, the periodic populations converge to the stationary populations of the sum of the two generators. This follows by expanding the two scalar exponential relaxation maps over one period to first order. Their limiting excited-to-ground ratio is
\[
 \frac{s_h+e^{F/2}s_c}{1+e^{F/2}}=\sqrt{s_hs_c}.
\]
The two forward-to-reverse flux ratios in the engine direction (up for hot, down for cold) therefore both equal \(e^{F/2}\). Both signed count imbalances have the same absolute value by periodicity and both normalized imbalances tend to \(\tanh(F/4)\). These are the equality conditions of (2) for \(B=2/q_h\). This checks the constant at finite affinity within the ideal jump model with rapid control. A contact or control-time overhead must be included if imposed in a different resource class.

The numerical checks evaluate (3) directly on a state coherent across degenerate energy bands and evaluate the finite-duration exponential relaxation maps in the saturation check. [Program](verify_traffic.py) · [Output](traffic_output.txt)
