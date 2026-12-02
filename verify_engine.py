"""Finite-volume checks of the fresh-contact trade-off, in units beta_h=1, beta_c=2."""
from fractions import Fraction
from itertools import product
from math import exp, fsum, lgamma, log, log1p, tanh


def logadd(a, b):
    return max(a, b)+log1p(exp(-abs(a-b)))


def entropy(p):
    return -p*log(p)-(1-p)*log1p(-p)


def mixture_levels(k):
    levels = []
    for j in range(k+1):
        p = j*log(1/16)+(k-j)*log(15/16)
        q = -k*log(2)
        energy = log(2)-logadd(p,q)
        log_deg = lgamma(k+1)-lgamma(j+1)-lgamma(k-j+1)
        levels.append((energy, log_deg))
    return levels


def thermal(levels, beta):
    exponents = [s-beta*e for e,s in levels]
    m = max(exponents)
    weights = [exp(x-m) for x in exponents]
    total = fsum(weights)
    mean = fsum(w*e for w,(e,_) in zip(weights,levels))/total
    var = fsum(w*(e-mean)**2 for w,(e,_) in zip(weights,levels))/total
    return mean, var, m+log(total)


def ising_exact(width):
    # Periodic square for width >= 3, dimensionless J=6 ln 2. Two internal colors for spin plus.
    k = width*width
    bonds = []
    if width >= 3:
        for i in range(k):
            row, col = divmod(i, width)
            bonds.append((i, row*width+(col+1)%width))
            bonds.append((i, ((row+1)%width)*width+col))
    max_cost = 6*len(bonds)
    z = m1 = e1 = e2 = walls_m = magnet = 0
    for spins in product((0,1), repeat=k):
        walls = sum(spins[i]!=spins[j] for i,j in bonds)
        nplus = sum(spins)
        mag = 2*nplus-k
        energy = 6*walls+nplus  # units ln 2
        # After summing colors, degeneracy cancels the nplus part of the weight.
        weight = 1 << (max_cost-6*walls)
        z += weight
        magnet += weight*mag*mag
        m1 += weight*mag
        walls_m += weight*walls*mag
        e1 += weight*energy
        e2 += weight*energy*energy
    assert m1 == 0 and walls_m == 0
    variance = Fraction(e2,z)-Fraction(e1,z)**2
    assert variance >= Fraction(magnet,4*z)
    print(f"Ising {width}x{width}: <M^2>/k^2={magnet/(z*k*k):.8f}, "
          f"Var(H)/k^2={float(variance)*log(2)**2/(k*k):.8f}")


def main():
    dh = entropy(0.5)-entropy(1/16)
    limit = 0.5*dh*tanh(dh/2)
    print("Two-product Gibbs mixture; u=1/k, cycle time 1, beta_h=1, beta_c=2")
    print("    k      eta gap    Var(H)/k^2     Qhot/k       Power/k")
    for k in (8,32,128,512,2048):
        levels = mixture_levels(k)
        u = 1/k
        hot,var,logz = thermal(levels,1.)
        cold,_,logzc = thermal(levels,1.+u)
        heat = (hot-cold)/k
        eta = (1-u)/2
        assert abs(logz) < 1e-10
        assert 0<heat and eta<0.5
        # At a pair of full Gibbs swaps the exact bath relative entropies add
        # to their Jeffreys divergence u*(hot-cold), equal to entropy production.
        d_hot_cold = u*hot+logzc-logz
        d_cold_hot = -u*cold+logz-logzc
        assert min(d_hot_cold,d_cold_hot) > 0
        assert abs((d_hot_cold+d_cold_hot)-u*k*heat)<1e-13
        print(f"{k:5d}   {u/2:10.7f}   {var/k**2:.8f}   {heat:.8f}   {eta*heat:.8f}")
    assert abs(heat-limit)<7e-4 and abs(var/k**2-dh**2/4)<5e-4
    print(f"Analytic hot heat-density limit {limit:.8f}; power-density limit {limit/2:.8f}")
    for width in (2,3,4):
        ising_exact(width)
    print("PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    main()
