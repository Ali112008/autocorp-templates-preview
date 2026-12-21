# -*- coding: utf-8 -*-
"""Regenerate every board frame (desktop + phone) for CARTPULSE from the live pages.

Frames are captured inside a same-origin iframe so the review bar and the mobile
nav can be hidden for the shot (they are scaffolding, not part of the design).
"""
import io, os, subprocess
from PIL import Image

B = 'http://localhost:8311/templates/cartpulse/'
OUT = '/downloads/bundle/templates/cartpulse/board'
TMP = '/tmp/frames'
WRAP = '/downloads/bundle/_m/frame.html'
os.makedirs(TMP, exist_ok=True)
os.makedirs(OUT, exist_ok=True)

DESK = [
    ('home.html#en', 'home-en'), ('home.html#ar', 'home-ar'),
    ('aisles.html#en', 'aisles-en'), ('aisles.html#ar', 'aisles-ar'),
    ('product.html#en', 'product-en'), ('product.html#ar', 'product-ar'),
    ('about.html#en', 'about-en'), ('about.html#ar', 'about-ar'),
    ('payment.html?seed=cart#en', 'payment-en'), ('payment.html?seed=cart#ar', 'payment-ar'),
    ('receipt.html?seed=order#en', 'receipt-en'), ('receipt.html?seed=order#ar', 'receipt-ar'),
]
PHONE = [
    ('product.html#ar', 'm-product-ar'), ('cart.html?seed=cart#ar', 'm-cart-ar'),
    ('cart.html?seed=cart#en', 'm-cart-en'), ('payment.html?seed=cart#ar', 'm-payment-ar'),
]

WRAPPER = '''<!doctype html><meta charset="utf-8">
<style>html,body{margin:0;background:#fff;overflow:hidden}
iframe{width:%(w)dpx;height:%(h)dpx;border:0;display:block}</style>
<iframe id="f" src="%(url)s"></iframe>
<script>
document.getElementById('f').addEventListener('load', function(){
  var d = this.contentDocument;
  var s = d.createElement('style');
  s.textContent = '.pg-bar,.mnav{display:none!important}' +
                  'html,body{padding-top:0!important;padding-bottom:0!important}' +
                  'body .foot{margin-bottom:0!important}';
  d.head.appendChild(s);
});
</script>'''


def chrome(url, out, w, h):
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-sandbox',
                    '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--window-size=%d,%d' % (w, h), '--virtual-time-budget=2600',
                    '--screenshot=%s' % out, url], capture_output=True, text=True)


def trim(im):
    im = im.convert('RGB')
    px = im.load()
    bottom = im.height
    for y in range(im.height - 1, 0, -1):
        row = [px[x, y] for x in range(0, im.width, 7)]
        if len(set(row)) > 1:
            bottom = min(im.height, y + 26)
            break
    return im.crop((0, 0, im.width, bottom))


def shoot(url, name, w, h):
    io.open(WRAP, 'w', encoding='utf-8').write(WRAPPER % {'w': w, 'h': h, 'url': B + url})
    tmp = os.path.join(TMP, name + '.png')
    chrome('http://localhost:8311/_m/frame.html', tmp, w + 20, h + 20)
    im = trim(Image.open(tmp).crop((0, 0, w, h)))
    im.save(os.path.join(OUT, name + '.jpg'), quality=88)
    print(name, im.size)


for url, name in DESK:
    shoot(url, name, 1440, 1000)

for url, name in PHONE:
    shoot(url, name, 390, 820)
