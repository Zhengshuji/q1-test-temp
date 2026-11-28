import itertools, sympy as sp
lam = sp.Symbol("lam")
H = sp.Matrix([[1,0,0,0],[0,1,0,0],[1,1,0,0]])
Z = sp.zeros(4,4); Z[0,0]=1
HZ = H*Z
print("HZ rows:", [list(HZ.row(i)) for i in range(3)])
best = None
for a1 in (0,1,2,3):
  for b1 in (0,1):
    for a2 in (0,1):
      for b2 in (0,1,3):
        for a3 in (0,2):
          for b3 in (0,1):
            G = sp.Matrix([[a1,b1,0,0],[a2,b2,0,0],[a3,b3,0,0]])
            P = lam*H - HZ - G
            ms=[sp.expand(P[list(r),list(c)].det()) for r in itertools.combinations(range(3),2) for c in itertools.combinations(range(4),2)]
            ms=[m for m in ms if m!=0]
            if not ms: continue
            g=sp.gcd_list(ms); g=g[0] if isinstance(g,list) else g
            d=sp.degree(sp.Poly(g,lam))
            if best is None or d<best[0]: best=(d,G.tolist())
print("best gcd degree at U=T:", best[0], best[1])
