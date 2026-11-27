import io
p = r'C:\Temp\B37Domain.lean'
s = io.open(p, encoding='utf-8').read()
s = s.replace(r'''      = Module.finrank K ↥Ksub
        - Module.finrank K ↥(Submodule.comap Ksub.subtype (LinearMap.ker L)) := by''',
r'''      = Module.finrank K ↥Ksub
        - Module.finrank K ↥(LinearMap.ker (L.domRestrict Ksub)) := by''')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched L6 statement')
