import io
p = r'tools\verification\exp_c_bad_component.py'
s = io.open(p, encoding='utf-8').read()
old_start = s.find("def main():")
old_end = s.find("if __name__ == '__main__':")
new = '''def main():
    import random
    rng = random.Random(20261111)
    vals = (-1, 0, 1)
    n, p = 5, 1
    C = [[F(1), F(0), F(0), F(0), F(0)]]
    n_inst = 0
    both = bad_only = good_only = admissible_none = 0
    examples_bad, examples_mixed = [], []
    trials = 0
    while n_inst < 30 and trials < 4000:
        trials += 1
        A = [[F(0), F(1), F(0), F(0), F(0)]]
        for i in range(1, n):
            A.append([F(rng.randrange(-1, 2)) for _ in range(n)])
        M = C + LQ.mul(C, A)
        k = n - rank(M)
        if k != 2:
            continue
        NK = LQ.ker_basis_cols(M)
        if not NK or len(NK[0]) != 2:
            continue
        for i in range(n):
            L0 = [[F(1) if j == i else F(0) for j in range(n)]]
            n_inst += 1
            ngood = nbad = 0
            for Rv in itertools.product(vals, repeat=n):
                R = [[F(x) for x in Rv]]
                tag, good = classify(A, C, L0, R, NK)
                if tag != 'admissible':
                    continue
                if good:
                    ngood += 1
                else:
                    nbad += 1
            if ngood + nbad == 0:
                admissible_none += 1
            elif ngood == 0:
                bad_only += 1
                if len(examples_bad) < 2:
                    examples_bad.append((A, L0, nbad))
            elif nbad == 0:
                good_only += 1
            else:
                both += 1
                if len(examples_mixed) < 2:
                    examples_mixed.append((A, L0, ngood, nbad))
    print(f'检查实例 {n_inst} 个（k=2, omega=1, q=2, r=1, L0=e_i, n=5；A 随机、仅取 k=2 者）')
    print(f'  可容许集为空：{admissible_none}')
    print(f'  可容许但**全坏**（坏分量可存在）：{bad_only}')
    print(f'  可容许且**全好**：{good_only}')
    print(f'  同一实例**既有好点又有坏点**：{both}')
    for A, L0, nb in examples_bad:
        print('  全坏例：A=', [[int(x) for x in r] for r in A], ' L0=', [[int(x) for x in r] for r in L0], ' 坏点=', nb)
    for A, L0, ng, nb in examples_mixed:
        print('  混合例：A=', [[int(x) for x in r] for r in A], ' L0=', [[int(x) for x in r] for r in L0], f' 好={ng} 坏={nb}')


'''
s = s[:old_start] + new + s[old_end:]
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched: random sampling')
