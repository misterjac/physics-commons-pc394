# A matching engine with a spatially local working Hamiltonian

Set Boltzmann's constant to one. The two fixed inverse temperatures satisfy $0<\beta_h<\beta_c$. Write $r=\beta_h/\beta_c$, $\eta_C=1-r$ and $\delta=\eta_C-\eta$. For $0<\delta\le\eta_C/2$, the engine below has efficiency $\eta_C-\delta$ and, with short control strokes, intensive power
$$
                 P/N=\Theta\!\left(\gamma\min\{1,k\delta\}\right).
$$
Here $k$ is the allowed number of three-state cells in a bath event, and $\gamma$ is a rate **per block**. The constants can depend on the fixed bath temperatures and microscopic energies. The total contact activity is of order $N\gamma/k$ under the timing specified below. All interactions in the working Hamiltonian are on-site or between nearest neighbors and have bounded strength independent of $N,k,\delta$. We first give a stochastic block contact, then a unitary collision realization with its resources made explicit.

## Three local states and an extensive energy difference

Take a square torus of $L\times L$ sites, $K=L^2$. The three on-site states consist of a single state with spin $\sigma=-1$ and two colors with spin $\sigma=+1$. The dimensionless Hamiltonian is
$$
 H_K=J\sum_{\langle i,j\rangle}{\bf1}_{\sigma_i\ne\sigma_j}
           +(\ln2)\sum_i{\bf1}_{\sigma_i=+1}
$$
for a sufficiently large, fixed $J$. There are at most $2K$ bonds. A single cell change alters $H_K$ by at most $4J+\ln2$, and $0\le H_K\le C K$ with $C=2J+\ln2$. Given the size limit $k\le N$, use $L=\lfloor\sqrt{k}\rfloor$, so $k/4\le K\le k$. For $L<3$ use the same on-site term with no bonds. This finite set of exceptional block sizes affects only constants.

Let $\nu_z\propto\exp(-z H_K)$ be the full Gibbs law on the three-state configurations. At $z=1$ the two colors compensate the on-site energy exactly. The spin marginal is the usual zero-field ferromagnetic Ising measure with a broken-bond penalty $J$. Write $M=\sum_i\sigma_i$ and $H_{\rm bond}$ for the first term in $H_K$. Global spin reversal leaves the spin marginal and $H_{\rm bond}$ invariant and sends $M$ to $-M$. Hence
$$
 \operatorname{Var}_{\nu_1}(H_K)
 =\operatorname{Var}_{\nu_1}(H_{\rm bond})
   +\frac{(\ln2)^2}{4}\operatorname{Var}_{\nu_1}(M)
 \ \ge c_0 K^2
$$
with $c_0>0$ uniform in $K$. Here are details of the low-temperature estimate used in the last step.

On the dual torus first consider **all** even edge sets with weights $q^{|G|}$, $q=e^{-J}$. Conditional on zero winding parity in both torus directions, these have exactly the Ising domain-wall law. Given such an edge set, a reference spin determines all spins by parity along paths. This assignment is single-valued by the even vertex degrees and the two winding parities. There are exactly two choices for the reference spin. For any prescribed simple cycle of length $\ell$, removing its edges from an even set containing it is injective into the unconstrained even sets. Its containment probability in the unconstrained law is at most $q^\ell$. The probability of a cycle of length at least $L$ is at most $4K\sum_{\ell\ge L}3^{\ell-1}q^\ell$, which tends to zero. This also bounds the probability of nonzero winding parity and therefore controls the conditioning denominator.

If two fixed spins differ, any path between them intersects an odd number of domain-wall edges, counted as crossings on the dual lattice. Decompose the even graph into simple cycles by following unused edges and splitting closed walks at repeated vertices. On the event with no long cycle they are all contractible. At least one cycle surrounds exactly one endpoint of the spin path. For a fixed point there are at most $4(2\ell+1)^2 3^{\ell-1}$ such cycles of length $\ell<L$. Lifting the cycle to a plane polygon enclosing a lift of the point puts a possible starting vertex within lattice distance $\ell$ in each coordinate. Choose that vertex, its first edge and at most three subsequent directions. Thus the probability of opposite spins is bounded by the long-cycle bound plus twice the sum of these local cycle bounds times $q^\ell$, divided by the zero-winding probability. The local sum starts at $\ell=4$. Fix $J$ sufficiently large and then take $L$ large to make the probability less than $1/4$, uniformly in both points. Summation gives $\mathbb E M^2\ge K^2/2$. For the finitely many smaller tori the full-support Gibbs energy variance is positive, so reducing $c_0$ covers them too.

For $0\le s\le1/K$ one has $\nu_{1+s}/\nu_1\ge e^{-s CK}\ge e^{-C}$. The formula $\operatorname{Var}(H)=\inf_m\mathbb E(H-m)^2$ gives the same uniform factor for the variance lower bound. Let $U(z)=\mathbb E_{\nu_z}H_K$. Since $-U'(z)=\operatorname{Var}_{\nu_z}(H_K)$, integrating up to $\min(\delta/r,1/K)$ proves the lower half of
$$
 U(1)-U(1+\delta/r)=\Theta\!\left(K\min\{1,K\delta\}\right).
$$
For the upper half use the energy range $CK$ and the elementary variance bound $C^2K^2/4$ at every $z$. This argument does not assume differentiability of a thermodynamic limit.

## Otto cycle and per-block activity

Use the Hamiltonian $\lambda H_K$ with $\lambda_h=1/\beta_h$ during the hot contact and $\lambda_c=\lambda_h(r+\delta)$ during the cold one. Their Gibbs parameters are exactly $1$ and $1+\delta/r$. The isolated work strokes simply scale $\lambda$. All energy eigenprojectors are common, so the populations stay fixed during a stroke of any duration.

During contact with bath $b$, a Poisson clock of rate $\gamma$ replaces the block by an independent Gibbs configuration $y$ drawn from $\nu_{\beta_b\lambda_b}$. Equivalently $w_{x\to y}=\gamma\nu_{\beta_b\lambda_b}(y)$ for $y\ne x$. These rates obey detailed balance, have total escape rate at most $\gamma$, and act on at most $K$ cells. Every potential transition has $\left|\Delta(\lambda_b H_K)\right|\le \lambda_h C K$. For these temperatures the fraction of clock rings with an actual change is also bounded below uniformly. Indeed a ground configuration has weight one before normalization, and a single-site change from all-minus costs at most $4J+\ln2$. Thus the maximal Gibbs atom is at most $[1+\exp(-(1+\eta_C/(2r))(4J+\ln2))]^{-1}<1$. This bound suffices at both contacts, regardless of the incoming state. Even if only jumps carrying nonzero heat are counted, their rate is of this order on the hot stroke: for any incoming energy e, the hot Gibbs probability of a different energy is at least Var(H_K)/(C K)^2, by the range and the lower variance bound.

Run each contact for $a/\gamma$ with fixed $a>0$, set $t=e^{-a}$, and write $\Delta U=U(1)-U(1+\delta/r)$. Each contact retains a fraction $t$ of the incoming law and supplies a fraction $1-t$ of its Gibbs law. Solving these two linear updates in the periodic state, the hot exit minus cold exit change in dimensionless energy is $g\Delta U$ with $g=(1-t)/(1+t)$. With heat positive into the working block and work positive out,
$$
 Q_h=\lambda_h g\Delta U,\qquad
 Q_c=-\lambda_c g\Delta U,\qquad
 W=Q_h+Q_c=(\lambda_h-\lambda_c)g\Delta U .
$$
Initial preparation of this periodic law changes only the startup transient. The work strokes exchange no heat and the stationary-cycle efficiency is exactly $1-\lambda_c/\lambda_h=\eta_C-\delta$.

Run $\lfloor N/K\rfloor$ disjoint blocks in parallel and leave the remaining cells idle. Their active fraction is at least one half. With a total stroke time of order $1/\gamma$ (including the idealization of instantaneous isolated strokes), the cycle time is $\Theta(1/\gamma)$. The previous formulas yield the opening power law and the mean total transition count per unit time is $\Theta(N\gamma/k)$. In particular fixed $\gamma>0$ and $k\delta$ bounded below allow a strictly positive power per cell along $\delta\downarrow0$. This example has $K$-cell bath contacts even though its working Hamiltonian has bounded nearest-neighbor terms.

There is also a bounded-rate implementation of the **work strokes**. Ramp $\lambda$ smoothly between its endpoints in time proportional to $(\lambda_h-\lambda_c)/\nu$ per stroke with $\max|\dot\lambda|\le\nu$. This bounds the slew of every local term by a constant times $\nu$. For fixed bath temperatures $\lambda_h-\lambda_c$ stays between two positive constants in the stated gap range. The resulting power for this cycle is
$$
 P/N=\Theta\!\left(\frac{\min\{1,k\delta\}}{\gamma^{-1}+\nu^{-1}}\right).
$$
For fixed $\gamma,\nu>0$ the coexistence construction therefore works with fixed positive ramp durations. If $\gamma$ grows with $\nu$ fixed, the ramp time limits this particular cycle. For contacts of duration $a/\gamma$, the cycle-averaged activity in this implementation is $\Theta((N/k)/(\gamma^{-1}+\nu^{-1}))$. The contact-on escape rate remains of order $\gamma$ per block.

## What resources a SWAP contact uses

A complete contact has an alternative realization. Supply a fresh $K$-site ancillary block with the same Hamiltonian $\lambda_bH_K$ in its Gibbs state at the bath temperature. Swap the entire working block and the ancilla, and then discard the ancilla. The resulting replacement has $t=0$ and $g=1$ in the heat and work formulas. Because the swap commutes with the sum of the two bare Hamiltonians, the block's heat gain is the ancilla's energy loss. A Hamiltonian proportional to the block swap implements the exchange in fixed time with a collective coupling. A Bernoulli choice to swap or do nothing instead realizes exactly the partial-reset contact map above.

One can also realize the complete swap with **spatially local, externally controlled interactions** in two adjacent layers. Write $H_0=\lambda_b(H_K^{\rm sys}+H_K^{\rm anc})$, denote each on-site interlayer swap by $S_i$, and set $U(t)=\prod_i\exp[-if(t)(I-S_i)]$, with $f(0)=0$, $f(t_*)=\pi/2$ and $\dot f$ zero at both ends. Drive the joint Hamiltonian as
$$
 H_{\rm joint}(t)=U(t)H_0U(t)^\dagger+i\dot U(t)U(t)^\dagger .
$$
Its propagator is $U(t)e^{-iH_0t}$. The final unitary is the exact layer swap times a free evolution and commutes with $H_0$. The endpoint Hamiltonians equal $H_0$, so the ensemble-average net work of this contact control is zero for every initial joint state. Each original nearest-neighbor term after conjugation is supported on at most two neighboring interlayer pairs. The derivative term is a sum of on-site interlayer terms. At fixed $t_*>0$ one may choose a smooth fixed pulse with bounded first and second derivatives; local Hamiltonian strengths and their rates of change are then uniformly bounded. With $t_*\asymp1/\gamma_N$, rescaling a fixed smooth pulse requires peak local contact strength of order $\gamma_N$ and permits a peak slew of order $\gamma_N^2$ in its derivative term. A hardware bound independent of $N$ on all local controls therefore restricts this implementation when $\gamma_N$ grows. Free phases do not affect populations in the diagonal engine.

This implementation consumes fresh, already thermal and spatially correlated ancillary layers and assumes simultaneous access to every paired site. The time to provide or equilibrate those layers is an additional physical resource. The extensive contact surface and driven collision protocol differ from thermalization of a single lattice by a permanent local Markov bath at its boundary. In particular the elementary layers of a coherent swap circuit and the transitions of the stochastic reset generator have different activity accounting. The stochastic-event bound above applies to the latter; the circuit establishes a separate collision-model realization at fixed contact time.
