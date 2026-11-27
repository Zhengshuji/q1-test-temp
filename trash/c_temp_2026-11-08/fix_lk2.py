import io
p = r'tools\verification\lk_vs_vik.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace('''def cols_of_ker(M):
    """M 的零空间（列向量基）。M: m×n。"""
    return LQ.ker_basis_cols(M)''',
'''def to_cols(M):
    """把 n×d 的矩阵（每行一个分量的排布）转成列向量列表。"""
    if not M:
        return []
    return [[M[i][j] for i in range(len(M))] for j in range(len(M[0]))]


def cols_of_ker(M):
    """M 的零空间（列向量基）。M: m×n。LQ.ker_basis_cols 返回 n×d 矩阵。"""
    return to_cols(LQ.ker_basis_cols(M))''')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched conv')
