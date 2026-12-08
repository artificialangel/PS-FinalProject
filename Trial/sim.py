import numpy as np, heapq, math
from scipy import stats, integrate, optimize

# DD constant
def h_const(k, n0, Pstar):
    df = n0 - 1
    def P(h):
        g = lambda t: stats.t.pdf(t, df) * (stats.t.cdf(h - t, df))**(k - 1)
        # P(T1 - Tj <= h for all j) = int f(t) * P(Tj >= t-h)^(k-1) = int f(t) * F(h-t)^(k-1)
        return integrate.quad(g, -60, 60, limit=400)[0]
    return optimize.brentq(lambda h: P(h) - Pstar, 0.01, 20)

# Problem 10.2 (Example 10.1, satuan menit): kedatangan mean 1.0; Zippytel mean 0.9; Klunkytel 2 server mean 1.8
def mm_queue(rng, servers, mean_ia, mean_sv, ncust=100):
    # FIFO single queue, 'servers' identical servers, empty & idle start; avg delay in queue of first ncust customers
    free = [0.0] * servers
    t = 0.0; tot = 0.0
    for i in range(ncust):
        t += rng.exponential(mean_ia)
        j = int(np.argmin(free)); start = max(t, free[j])
        tot += start - t
        free[j] = start + rng.exponential(mean_sv)
    return tot / ncust

def Zip(rng): return mm_queue(rng, 1, 1.0, 0.9)
def Klu(rng): return mm_queue(rng, 2, 1.0, 1.8)

# Problem 10.4: job shop
MACH = [3, 2, 4, 3, 1]
ROUTE = {1: [3, 1, 2, 5], 2: [4, 1, 3], 3: [2, 5, 1, 4, 3]}
MEAN = {1: [0.50, 0.60, 0.85, 0.50], 2: [1.10, 0.80, 0.75], 3: [1.20, 0.25, 0.70, 0.90, 1.00]}

def jobshop(rng, mach, warm=80.0, run=720.0, ia=0.25):
    T = warm + run
    ev = []; cnt = 0
    def push(t, typ, data):
        nonlocal cnt; cnt += 1; heapq.heappush(ev, (t, cnt, typ, data))
    busy = [0] * 5; q = [[] for _ in range(5)]
    push(rng.exponential(ia), 'arr', None)
    dsum = {1: 0.0, 2: 0.0, 3: 0.0}; dn = {1: 0, 2: 0, 3: 0}
    def erl(m): return rng.gamma(2, m / 2)
    def start(st, job, t):
        # job = [type, stage, arrtime_at_station, totdelay]
        if t >= warm: dsum[job[0]] += t - job[2]; dn[job[0]] += 1
        busy[st] += 1
        push(t + erl(MEAN[job[0]][job[1]]), 'dep', (st, job))
    def route(job, t):
        job[2] = t
        st = ROUTE[job[0]][job[1]] - 1
        if busy[st] < mach[st]: start(st, job, t)
        else: q[st].append(job)
    while ev:
        t, _, typ, d = heapq.heappop(ev)
        if t > T: break
        if typ == 'arr':
            ty = rng.choice([1, 2, 3], p=[.3, .5, .2])
            route([int(ty), 0, t, 0.0], t)
            push(t + rng.exponential(ia), 'arr', None)
        else:
            st, job = d; busy[st] -= 1
            if q[st]:
                start(st, q[st].pop(0), t)
            job[1] += 1
            if job[1] < len(ROUTE[job[0]]):
                route(job, t)
            # job selesai (delay tercatat per tugas saat mulai dilayani)
    return 0.3 * len(ROUTE[1]) * dsum[1] / dn[1] + 0.5 * len(ROUTE[2]) * dsum[2] / dn[2] + 0.2 * len(ROUTE[3]) * dsum[3] / dn[3]

# DD procedure
def DD(gens, n0, Pstar, dstar, rng_list):
    k = len(gens); h = h_const(k, n0, Pstar)
    first = [np.array([g(r) for _ in range(n0)]) for g, r in zip(gens, rng_list)]
    xb1 = [x.mean() for x in first]; s2 = [x.var(ddof=1) for x in first]
    N = [max(n0 + 1, math.ceil(h * h * s / dstar**2)) for s in s2]
    second = [np.array([g(r) for _ in range(N[i] - n0)]) for i, (g, r) in enumerate(zip(gens, rng_list))]
    xb2 = [x.mean() for x in second]
    out = []
    for i in range(k):
        W1 = (n0 / N[i]) * (1 + math.sqrt(1 - (N[i] / n0) * (1 - (N[i] - n0) * dstar**2 / (h * h * s2[i]))))
        out.append(dict(h=h, xb1=xb1[i], s2=s2[i], N=N[i], xb2=xb2[i], W1=W1, W2=1 - W1, xt=W1 * xb1[i] + (1 - W1) * xb2[i]))
    return out
