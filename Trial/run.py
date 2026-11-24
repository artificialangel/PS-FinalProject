import sys; sys.path.insert(0, '.')
from sim import *
import json
R = {}

# 10.2 (a)
rz = np.random.default_rng(101); rk = np.random.default_rng(202)
Z = np.array([Zip(rz) for _ in range(5)]); K = np.array([Klu(rk) for _ in range(5)])
D = Z - K; n = 5; m = D.mean(); s2 = D.var(ddof=1); t = stats.t.ppf(.95, n - 1); hw = t * math.sqrt(s2 / n)
R['a'] = dict(Z=Z.tolist(), K=K.tolist(), D=D.tolist(), mean=m, s2=s2, t=t, hw=hw, lo=m - hw, hi=m + hw)

# (b)
Z5 = Z; K10 = np.concatenate([K, np.array([Klu(rk) for _ in range(5)])])
n1, n2 = 5, 10; s1 = Z5.var(ddof=1); s2k = K10.var(ddof=1)
v1, v2 = s1 / n1, s2k / n2; f = (v1 + v2)**2 / (v1**2 / (n1 - 1) + v2**2 / (n2 - 1)); tf = stats.t.ppf(.95, f)
diff = Z5.mean() - K10.mean(); hwb = tf * math.sqrt(v1 + v2)
R['b'] = dict(K10=K10.tolist(), xz=Z5.mean(), xk=K10.mean(), s1=s1, s2=s2k, f=f, tf=tf, diff=diff, hw=hwb, lo=diff - hwb, hi=diff + hwb)

# (c)
out = DD([Zip, Klu], 20, .9, .4, [np.random.default_rng(303), np.random.default_rng(404)])
R['c'] = out

# 10.4
cfgs = {1: [4, 2, 4, 3, 1], 2: [3, 3, 4, 3, 1], 4: [3, 2, 4, 4, 1]}
rngs = [np.random.default_rng(1000 + i) for i in range(3)]
gens = [(lambda r, c=c: jobshop(r, c)) for c in cfgs.values()]
out2 = DD(gens, 20, .9, 1.0, rngs)
R['d'] = out2

json.dump(R, open('res.json', 'w'), indent=1, default=float)
for k, v in R.items(): print(k, json.dumps(v, default=float)[:1500]); print()
