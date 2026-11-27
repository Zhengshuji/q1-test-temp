import io
p = r'tools\verification\rank_only_omega2.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace("""if __name__ == '__main__':
    main()""",
"""def search():
    \"\"\"在固定秩不变量下搜"答案不同"的例子。\"\"\"
    import itertools as it
    U = sp.Matrix([[1, 0], [0, 1], [0, 0]])
    target = (2, 2, 3, 2)
    buckets = {}
    for entries in it.product(range(-1, 2), repeat=6):
        G = sp.Matrix([[entries[0], entries[1]], [entries[2], entries[3]], [entries[4], entries[5]]])
        r = ranks(U, G)
        key = (r['rankU'], r['rankG'], r['rank_UG'], r['rank_U_stacked'])
        if key != target:
            continue
        ms, g, ok = minors_and_gcd(U, G)
        buckets.setdefault(ok, []).append((entries, sp.factor(g) if g is not None else None))
    for ok in (True, False):
        lst = buckets.get(ok, [])
        print(f'不变量的答案 {ok}: {len(lst)} 个')
        for e, g in lst[:3]:
            print('   G =', e, ' gcd =', g)
    if buckets.get(True) and buckets.get(False):
        print('⟹ 同一组秩不变量下**答案不同** ⟹ 秩-only 猜想在 omega=2 **不成立**')
    else:
        print('⟹ 未找到同不变量下的反例（本搜索范围内）')


if __name__ == '__main__':
    main()
    print()
    search()""")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched: search')
