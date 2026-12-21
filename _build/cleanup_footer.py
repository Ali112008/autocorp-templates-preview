# -*- coding: utf-8 -*-
"""Remove the dead space left under the footer by the retired bottom bar.

Ali, 21 Dec 7:41 pm: every template had a large empty band under the footer —
body/html padding reserved for the seven-link bar that no longer exists. This
strips that padding, the legacy `.pagebar` block, and its CSS. Idempotent.
"""
import io, os, re, glob

ROOT = '/downloads/bundle/templates'
PATS = [
    (r'html\{padding-bottom:58px\}', ''),
    (r'body\{padding-bottom:58px\}', ''),
    (r'\.foot\{margin-bottom:58px;height:auto\}', '.foot{height:auto}'),
    (r'\.foot\{margin-bottom:58px\}', ''),
    (r'html body \.foot\{margin-bottom:58px\}', ''),
    (r'html body \.foot\{height:auto;min-height:96px;margin-bottom:64px;padding-block:26px\}',
     'html body .foot{height:auto;min-height:96px;padding-block:26px}'),
    (r'\s*\.pagebar\{[^}]*\}', ''),
    (r'\s*\.pagebar a\{[^}]*\}', ''),
    (r'\s*\.pagebar a:hover,\.pagebar a\[aria-current\]\{[^}]*\}', ''),
]

def clean(html):
    for pat, rep in PATS:
        html = re.sub(pat, rep, html)
    # legacy fixed page bar markup + its hash script
    html = re.sub(r'<div class="pagebar"[\s\S]*?</div>\s*(?:<script>[\s\S]*?</script>)?\s*', '', html)
    return html

def run():
    n = 0
    for f in glob.glob(os.path.join(ROOT, '*', '*.html')):
        h = io.open(f, encoding='utf-8').read()
        h2 = clean(h)
        if h2 != h:
            io.open(f, 'w', encoding='utf-8').write(h2)
            n += 1
    print('cleaned', n, 'pages')

if __name__ == '__main__':
    run()
