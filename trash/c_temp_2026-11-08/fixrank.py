import io
p = r'tools\verification\exp_c_constrained_final.py'
s = io.open(p, encoding='utf-8').read()
helper = '''
def my_rank(M):
    """精确有理高斯消元求秩（不依赖 sympy）。"""
    if not M:
        return 0
    A = [list(map(F, row)) for row in M]
    rows, cols = len(A), len(A[0])
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for i in range(rows):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [A[i][j] - f * A[r][j] for j in range(cols)]
        r += 1
        if r == rows:
            break
    return r


'''
s = s.replace("def lq(rows):", helper + "def lq(rows):")
s = s.replace("LQ.rank(", "my_rank(")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched: local my_rank')
