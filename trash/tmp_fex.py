import sys
sys.path.insert(0,'tools/verification'); sys.path.insert(0,'tools/exact_linalg'); sys.path.insert(0,'tools/ledger')
from fractions import Fraction as F
import linalg_q as LQ, z_generator as ZG, toeplitz_criterion as TC, c208_q0_lower_bound as Q0
import qmin_exact as QE
import importlib.util as iu
spec=iu.spec_from_file_location('F2','proof/fernando_2gap/verify.py'); m=iu.module_from_spec(spec); spec.loader.exec_module(m)
A,C,L0=m.A,m.C,m.L0
n,p,r=len(A),len(C),len(L0)
import qmin_scan_pr as QR
CA=LQ.mul(C,A); W=[x[:] for x in C]+[x[:] for x in CA]; r1=LQ.rank(W)
q0=Q0.eta_and_q0(A,C,L0)[0]; n0=LQ.rank(QR.observability_matrix(A,C))
K=ZG.ker_cols([list(x) for x in C]+[list(x) for x in L0]); k=len(K[0])
print(f'公开例子：n={n} p={p} r={r} q0={q0} n0={n0} ⟹ 阶区间 [{q0},{n0-p}]；dim K={k}')
for q in range(q0, n0-p+1):
    d=n-p-q
    if d<0: continue
    tested=adm=good=integer=0; his=set(); witness=None
    for Z in QE.enumerate_Z(d,k,K,QE.GRID):
        tested+=1
        L=ZG.L_from_Z(A,C,L0,Z,q)
        if L is None or not LQ.condA(A,C,L): continue
        adm+=1
        res=TC.analyse(A,C,L); his.add(res['h'])
        if res['five_b']:
            good+=1
            if witness is None: witness=L
        elif res['h']>=q+r1: integer+=1
    print(f'  q={q}（d={d}, dim Gr={d*(k-d)}）：扫描 {tested}，(5a)-可行 {adm}，成功 {good}，整数障碍 {integer}，h∈{sorted(his)}，q+r1={q+r1}')
    if witness is not None:
        print('   见证：')
        for row in witness: print('    ',[str(x) for x in row])
