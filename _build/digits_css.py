# -*- coding: utf-8 -*-
import io, glob
STYLE = ('<style id="latin-digits">'
         'html[dir="rtl"] body,html[dir="rtl"] body *{font-feature-settings:"locl" 0;}'
         '.price,.amt,.step-k,.steps a,.steps span,.qty span,.wallet span,.sum .row span,.facts li span,.line .amt{white-space:nowrap;}'
         '</style>')
n = 0
for f in glob.glob('/downloads/bundle/templates/*/*.html'):
    s = io.open(f, encoding='utf-8').read()
    if 'id="latin-digits"' in s:
        i = s.find('<style id="latin-digits">')
        j = s.find('</style>', i) + 8
        s = s[:i] + STYLE + s[j:]
    else:
        s = s.replace('</head>', STYLE + '</head>')
    io.open(f, 'w', encoding='utf-8').write(s)
    n += 1
print('digits css in', n, 'files')
