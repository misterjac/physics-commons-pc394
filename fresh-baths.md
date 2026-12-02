# A sharp scaling boundary for fresh thermal contacts

## Set-up and inequality

Consider an engine and cyclic auxiliaries returning to their initial joint state, in a cycle of duration $T$. Initially the working body and all incoming bath blocks are independent. Block $j$ arrives at equilibrium $\tau_j=e^{-\beta_j H_j}/Z_j$, at one of two fixed positive temperatures with $\beta_h<\beta_c$. Any cyclic unitary protocol may use these blocks. Include switching work and count all strokes in $T$. Interaction energies vanish or are accounted for at the boundaries; a classical work control exchanges energy without entropy. This includes arbitrary coherent interactions inside a contact and memory carried across contacts. Write $h=Q_h/T>0$, $Q_c^{\rm out}=(1-\eta)Q_h$, and $\delta=\eta_C-\eta$ with $\eta_C=1-\beta_h/\beta_c$. The power is $P=\eta h$. The argument uses no Markov approximation.

Let $E_j=\operatorname{Tr}\tau_j H_j$ and define the single-contact resource $\ell_j(s)=\log\operatorname{Tr}\tau_j e^{s(H_j-E_j)}$. Exact entropy accounting and subadditivity give
$$
 \beta_c\delta Q_h=\Sigma
 =D\left(\rho_f\,\middle\|\,\rho_{S,f}\otimes\bigotimes_j\tau_j\right)
 \ge\sum_j D(\rho_{j,f}\|\tau_j).
$$
The equality follows from conservation of total von Neumann entropy, cyclic system entropy and the product initial state. The omitted nonnegative term is the total correlation between all final subsystems. Gibbs variational duality, testing each marginal with $s(H_j-E_j)$, gives $D(\rho_{j,f}\|\tau_j)\ge s(\langle H_j\rangle_f-E_j)-\ell_j(s)$. In particular, with $u,v\ge0$ one has the entire two-bath family
$$
 h[u+(1-\eta)v-\beta_c\delta]
 \le T^{-1}\sum_{h}\ell_j(-u)+ T^{-1}\sum_{c}\ell_j(v). \tag{1}
$$
This formulation accounts for correlations and coherences produced by the engine without treating them as incoming resources. If a memory or supply of fresh blocks must itself be reset in a specified time, its rate must be included in the budget of the model.

Suppose $T^{-1}\sum_{j\in b}\ell_j(\pm s)\le K_b s^2/2$ for the relevant sign, locally for $0\le s\le s_0$ with $s_0>0$ independent of system size. Let $G=1/K_h+(1-\eta)^2/K_c$. Taking $u=2\beta_c\delta/(G K_h)$, $v=2\beta_c\delta(1-\eta)/(G K_c)$ in (1) gives
$$
 P\le \frac{2\eta\beta_c\delta}{G}. \tag{2}
$$
The tilts are in range for all sufficiently small $\delta$, since $u\le2\beta_c\delta$ and $v\le 2\beta_c\delta/(1-\eta)$ and $1-\eta\ge\beta_h/\beta_c>0$. If a bath has identically zero $K_b$, it supplies no energy change at finite entropy cost near the nominal point implied by these hypotheses (a thermal block with a constant Hamiltonian cannot carry heat); use the limiting inequality when considering positive coefficients tending to zero. A bounded block energy range $q_j$ always gives $\ell_j(s)\le q_j^2s^2/8$ for all real $s$: the second derivative is its variance in a tilted Gibbs state, which is at most $q_j^2/4$, and both the centered mean and the log function vanish to first order at zero. Independent subblocks give a **sum** of these squared ranges. There is also the elementary heat-throughput constraint $Q_h\le\sum_{j\in h}q_j$, $Q_c^{\rm out}\le\sum_{j\in c}q_j$.

## Necessary and achievable scaling

Here is one precise specification of bath resources. Let $N$ be the number of working sites. Contact blocks contain up to $k_N\le N$ sites, each with a fixed energy unit. During time $T$ at most $C N\gamma_N T/k_N$ fresh blocks are used, for the two baths combined. Their ranges are at most $C_1 k_N$. For a given $1\le m_N\le k_N$, require the centered log moments of each incoming block to be bounded by $C_2 k_N m_N s^2$ in the uniform tilt interval. Constants are size-independent; the tilts carry inverse-energy units. Thus $m_N=1$ allows ordinary extensive thermal fluctuations, and $m_N=k_N$ permits coexistence with a variance of order $k_N^2$. A variance at one temperature alone does not establish a uniform moment bound.

For efficiency approaching Carnot, (2) and throughput imply
$$
 \frac{P}{N}=O\!\left(\gamma_N\min\{1,m_N\delta_N\}\right). \tag{3}
$$
Here and below efficiencies are measured with fixed baths and fixed microscopic energy units. The bound is on the worst-case performance in this resource class. It does not assert that a particular member with large thermal fluctuations will function as an engine.

There are engines *in the same class* achieving the order on the right of (3). Split each thermal block into independent clusters of size $m\asymp m_N$, with the extensive range and the first-order energy fluctuation of [the three-state construction](engine.md), and use $\asymp k_N/m$ such clusters. For integer or competing shape constraints take the largest square no larger than $m_N$ and pack a whole number of clusters; unused independent sites can have zero energy. At least a constant fraction of sites participates, also when a single block fits in the working system. Each cluster contributes at most $O(m^2s^2)$ to the block log moment by the range bound, uniformly in temperature. Work and heat add. A simultaneous SWAP of all clusters in parallel with a collection of fresh blocks of size at most $k_N$ at each of the two temperatures takes order $1/\gamma_N$ time per cycle in the contact model; strengths and stroke overheads are specified in the construction. Near Carnot the hot and cold mean cluster energies differ by $\Theta(m\min\{1,m\delta_N\})$. This proves a matching lower bound for (3).

Consequently, at a **specified** deficit sequence $\delta_N\downarrow0$, an intensive power bounded away from zero is permitted in the class exactly when $\liminf_N \gamma_N\min\{1,m_N\delta_N\}>0$. If this expression tends to zero, every such engine has vanishing intensive power. Intermediate oscillatory cases obey the same subsequence bounds. In power laws $\gamma_N\asymp N^a$, $m_N\asymp N^b$ and $\delta_N\asymp N^{-c}$ with $c>0$, feasibility is equivalent to $a\ge0$ and $a+b\ge c$. If the deficit path can be freely chosen, there exists such a path exactly when $\liminf\gamma_N>0$ and $\gamma_Nm_N\to\infty$: necessity follows by bounding the product in (3) by each factor; for sufficiency take $\delta_N$ of order $1/\inf_{j\ge N}(\gamma_jm_j)$ for large $N$. These are existence and exclusion statements for the class with the indicated time and resource budgets. For a finite speed of working-body control one must count its time as well. In particular with bounded nonzero contact and ramp speeds the examples still reach nonzero power density for $m_N\delta_N$ of order one. If $\gamma_N$ grows without bound, the full lower envelope uses fast work strokes and correspondingly fast contacts. The explicit layer-SWAP control then needs local peak strength of order $\gamma_N$ and may require slew of order $\gamma_N^2$.

## An elementary coexistence model and its limiting power

A second explicit construction illustrates (3) without using a phase-transition theorem. For $m$ binary sites let $P_m,Q_m$ be products of Bernoulli laws with success probabilities $p=1/16$, $q=1/2$. Define a dimensionless energy $H_m(x)=-\log[(P_m(x)+Q_m(x))/2]$. It has range $O(m)$ and changing any single site changes the energy by at most $\log15$. It is a collective many-body function of the occupation count. The short-range three-state Hamiltonian in the companion proof supplies a spatially local realization.

At dimensionless inverse temperature one the thermal law is exactly the equal mixture of the two products. Under each component, $H_m/m$ converges in probability and in mean square to its binary entropy $h(p)$ or $h(q)$. The law of large numbers for the empirical count gives the two single-component log densities; the other component's typical log likelihood is smaller by the strictly positive binary relative entropy. The term $\log 2/m$ vanishes and $H_m/m$ is uniformly bounded. Thus $\operatorname{Var}_1(H_m)/m^2\to[h(q)-h(p)]^2/4>0$. Since a tilt $0\le u\le1/m$ changes the Radon–Nikodym density by bounded factors, it preserves a lower bound of order $m^2$ on the variance (minimize $\mathbb E[(H_m-z)^2]$ over constants). Integrating the heat capacity gives order $m^2 u$ for the change in mean on this interval; monotonicity and the total range give order $m$ for larger $u$ near zero.

More precisely at $u=c/m$ with fixed $c>0$, the tilted mean weights the two components by $\exp[-cH_m/m]$. The mean energy decrease per site tends to
$$
 \frac{h(q)-h(p)}2\tanh\!\left[\frac c2(h(q)-h(p))\right].
$$
Use $H_h=H_m/\beta_h$ and $H_c=(1+u)H_m/\beta_c$. A complete thermalization at each setting, interspersed with isolated changes of scale, gives $\eta=1-(1+u)\beta_h/\beta_c$, hence $\delta=u\beta_h/\beta_c$. The work per site and cycle tends to the displayed positive limit times $\eta_C/\beta_h$. [Reproducible calculation](verify_engine.py)

Separate finite-reservoir relative-entropy identities, thermal SWAP engines and phase-coexistence mechanisms predate this argument. [Sources and comparison](literature.md)
