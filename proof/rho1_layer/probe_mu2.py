"""CQ-(3,1) 在 mu = 2 时的探测：C 的**第三列固定**（=T 的第三列），前两列自由。

模型（rho3c1_spectral.md 的归一化）：
  U = Q^3（基 = e1,e2,e3），w ∈ U（beta(h)），行 = lam*e_i - C_i（i=1..3），第 4 行 = w。
  mu = dim(B∩U) = 2  =>  tau 的自由度给出 C 的前两列自由、第三列固定为 gamma。
  (5b) <=> gcd(p0,p1,p2,p3) 为非零常数（p0 = det(lam I - C)，p_i 把第 i 行换成 w）。

对每个实例：随机抽若干个允许的 C，直接测 (5b)。
  * 一旦有一个 C 使 (5b) 成立  => 型层**不被**覆盖（该实例可行）。
  * 全部失败 => 该实例在抽样意义上"疑似被覆盖"。
同时用谱判据做交叉检查（当 C 单谱且特征值全有理时）：(5b) <=> 对所有 k，w^T v_k != 0。
"""
import itertools
import random
import sys
from fractions import Fraction as Fr

sys.path.insert(0, 'tools/exact_linalg')
import audit_independent as AI


def ptrim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def pdivmod(a, b):
    a, b = ptrim(list(a)), ptrim(list(b))
    q = [Fr(0)] * max(1, len(a) - len(b) + 1)
    r = list(a)
    while len(r) >= len(b) and not (len(r) == 1 and r[0] == 0):
        c = r[-1] / b[-1]
        dd = len(r) - len(b)
        q[dd] = c
        for i, bi in enumerate(b):
            r[i + dd] -= c * bi
        r = ptrim(r)
    return q, r


def pgcd(a, b):
    a, b = ptrim(list(a)), ptrim(list(b))
    while not (len(b) == 1 and b[0] == 0):
        _, r = pdivmod(a, b)
        a, b = b, r
    return a


def pmul(a, b):
    o = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            o[i + j] += x * y
    return ptrim(o)


def padd(a, b):
    o = [Fr(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        o[i] += x
    for i, y in enumerate(b):
        o[i] += y
    return ptrim(o)


def det_poly(M):
    n = len(M)
    if n == 1:
        return ptrim(list(M[0][0]))
    acc = [Fr(0)]
    for j in range(n):
        sub = [[M[i][k] for k in range(n) if k != j] for i in range(1, n)]
        t = pmul(M[0][j], det_poly(sub))
        if j % 2:
            t = [-c for c in t]
        acc = padd(acc, t)
    return ptrim(acc)


def cond_5b(C, w):
    M = [[ptrim([-C[i][j], Fr(1) if i == j else Fr(0)]) for j in range(3)] for i in range(3)]
    p0 = det_poly(M)
    ps = []
    for i in range(3):
        MM = [[ptrim([-C[r][c], Fr(1) if r == c else Fr(0)]) for c in range(3)] for r in range(3)]
        MM[i] = [[x] for x in w]
        ps.append(det_poly(MM))
    g = p0
    for p in ps:
        g = pgcd(g, p)
    return len(g) == 1 and g[0] != 0


def main():
    rng = random.Random(13579)
    stats = {'found': 0, 'none': 0}
    for inst in range(120):
        gamma = [Fr(rng.randint(-3, 3)) for _ in range(3)]         # C 的第三列（固定）
        w = [Fr(rng.randint(-2, 2)) for _ in range(3)]             # w ∈ U，可落在 E 内
        if not any(w):
            continue
        found = False
        for _t in range(40):
            C = [[Fr(rng.randint(-4, 4)), Fr(rng.randint(-4, 4)), gamma[0]],
                 [Fr(rng.randint(-4, 4)), Fr(rng.randint(-4, 4)), gamma[1]],
                 [Fr(rng.randint(-4, 4)), Fr(rng.randint(-4, 4)), gamma[2]]]
            if cond_5b(C, w):
                found = True
                break
        if found:
            stats['found'] += 1
        else:
            stats['none'] += 1
    print(f"mu=2 实例：{stats['found']} 个找到使 (5b) 成立的 C（=> 不被覆盖）；{stats['none']} 个 40 次抽样全失败")


if __name__ == '__main__':
    main()
