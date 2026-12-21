# -*- coding: utf-8 -*-
import io, glob, re
AR = '٠١٢٣٤٥٦٧٨٩'
LAT = '0123456789'
tbl = {ord(a): l for a, l in zip(AR, LAT)}
n = 0
for f in glob.glob('/downloads/bundle/templates/*/*.html'):
    s = io.open(f, encoding='utf-8').read()
    t = s.translate(tbl)
    if t != s:
        io.open(f, 'w', encoding='utf-8').write(t)
        n += 1
print('converted files:', n)
