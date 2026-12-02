"""Reproduce the two-bath traffic checks using the Python standard library."""

import cmath
import math


def matrix(f):
    return [[f(i, j) for j in range(4)] for i in range(4)]


def adjoint(a):
    return matrix(lambda i, j: a[j][i].conjugate())


def mul(a, b):
    return matrix(lambda i, j: sum(a[i][k]*b[k][j] for k in range(4)))


def combine(*terms):
    return matrix(lambda i, j: sum(c*a[i][j] for c, a in terms))


def trace(a):
    return sum(a[i][i] for i in range(4))


def dissipator(jump, rho):
    adj = adjoint(jump)
    rate = mul(adj, jump)
    return combine((1, mul(mul(jump, rho), adj)), (-0.5, mul(rate, rho)),
                   (-0.5, mul(rho, rate)))


def coherent_check():
    energies = (0, 0, 2, 2)
    pops = (0.45, 0.27, 0.2, 0.08)
    beta = 0.6
    up = matrix(lambda i, j: (1 + 0.5j*(i-j))/(1+i+j) if i >= 2 > j else 0)
    down = combine((math.exp(beta), adjoint(up)))  # square-root KMS factor for q=2
    h = matrix(lambda i, j: energies[i] if i == j else 0)
    fourier = matrix(lambda i, j: cmath.exp(0.5j*math.pi*i*j)/2)

    def from_spectral(values):
        diag = matrix(lambda i, j: values[i] if i == j else 0)
        return mul(mul(fourier, diag), adjoint(fourier))

    rho = from_spectral(pops)
    log_rho = from_spectral([math.log(p) for p in pops])
    sigma_state = combine((1, dissipator(up, rho)), (1, dissipator(down, rho)))
    heat = trace(mul(h, sigma_state)).real
    entropy = -trace(mul(log_rho, sigma_state)).real - beta*heat
    up_eig = mul(mul(adjoint(fourier), up), fourier)
    down_eig = mul(mul(adjoint(fourier), down), fourier)
    pairs = [(pops[n]*abs(up_eig[m][n])**2, pops[m]*abs(down_eig[n][m])**2)
             for m in range(4) for n in range(4)]
    micro_heat = sum(2*(f-b) for f, b in pairs)
    micro_entropy = sum((f-b)*math.log(f/b) for f, b in pairs if f > 1e-28 and b > 1e-28)
    assert abs(rho[0][2]) > 0.01
    assert abs(heat-micro_heat) < 1e-12 and abs(entropy-micro_entropy) < 1e-12

    coupling = matrix(lambda i, j: complex(i+j+1, i-j)/(1+i*j))
    comm = matrix(lambda i, j: (energies[i]-energies[j])*coupling[i][j])
    complete = mul(adjoint(comm), comm)
    pinched = matrix(lambda i, j: complete[i][j] if energies[i] == energies[j] else 0)
    terms = []
    for gap in (-2, 0, 2):
        block = matrix(lambda i, j: coupling[i][j] if energies[i]-energies[j] == gap else 0)
        terms.append((gap*gap, mul(adjoint(block), block)))
    freq_sum = combine(*terms)
    error = max(abs(freq_sum[i][j]-pinched[i][j]) for i in range(4) for j in range(4))
    assert error < 1e-12
    print("Coherent 4-level state, two degenerate energy bands")
    print(f"heat-current residual: {abs(heat-micro_heat):.3e}")
    print(f"entropy-production residual: {abs(entropy-micro_entropy):.3e}")
    print(f"energy-weighted commutator pinching residual: {error:.3e}")


def otto(period):
    # Half a period at each bath. Instantaneous diagonal work strokes change the gap.
    # Downward rate selection makes the two bath traffics equal in the fast limit.
    hot_gap, cold_gap = 2.0, 1.2
    beta_h, beta_c = 1.0, 2.0
    aff = beta_c*cold_gap - beta_h*hot_gap
    down_h, down_c = 1.0, math.exp(aff/2)
    up_h, up_c = down_h*math.exp(-beta_h*hot_gap), down_c*math.exp(-beta_c*cold_gap)
    rate_h, rate_c = up_h+down_h, up_c+down_c
    target_h, target_c = up_h/rate_h, up_c/rate_c
    th = period/2
    step_h, step_c = -math.expm1(-rate_h*th), -math.expm1(-rate_c*th)
    denominator = -math.expm1(-(rate_h+rate_c)*th)
    p0 = (step_c*target_c+(1-step_c)*step_h*target_h)/denominator
    dp = step_h*step_c*(target_h-target_c)/denominator
    p1 = p0+dp
    assert abs((target_c+(p1-target_c)*(1-step_c))-p0) < 1e-14

    def traffic(start, target, step, up, down):
        integrated_p = target*th+(start-target)*step/(up+down)
        return (up*th + (down-up)*integrated_p)/period

    rh = traffic(p0, target_h, step_h, up_h, down_h)
    rc = traffic(p1, target_c, step_c, up_c, down_c)
    h = hot_gap*dp/period
    eta = 1-cold_gap/hot_gap
    delta = (1-beta_h/beta_c)-eta
    total = rh + rc
    cap_cost = 1/hot_gap+(1-eta)/cold_gap
    heat_cap = total/cap_cost*math.tanh(beta_c*delta/(2*cap_cost))
    g = 1/(rh*hot_gap**2)+(1-eta)**2/(rc*cold_gap**2)
    heat_weighted = math.sqrt(total/g)*math.tanh(beta_c*delta/(2*math.sqrt(total*g)))
    assert 0 < h <= heat_weighted + 1e-12 and heat_weighted <= heat_cap + 1e-12
    return h/heat_cap, h/heat_weighted


def main():
    coherent_check()
    print("Two-bath Otto cycle, heat-current ratios to the two bounds")
    print(" period     packet-cap ratio     second-moment ratio")
    ratios = []
    for period in (4, 1, 0.25, 0.0625, 0.015625):
        cap, weighted = otto(period)
        print(f"{period:8.6f}    {cap:.9f}          {weighted:.9f}")
        ratios.append(cap)
    assert all(a < b for a, b in zip(ratios, ratios[1:]))
    assert ratios[-1] > 0.99999
    print("PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the checks are active.")
    main()
