"""Scale the fire-form animation sheets to one common character size and
write strips plus anchor metadata for the browser prototype."""
import json, sys
from PIL import Image

SRC = 'assets/sprites/hero/fire/'
OUT = 'prototype/sprites/'
STAND = 300  # standing height in output pixels (2x the 150px game size)
# name: frame w, frame h, frame count, standing height measured in source px
SPEC = {
    'idle':   (352, 640, 16, 611),
    'run':    (640, 608, 12, 606),
    'jump':   (352, 640, 12, 618),
    'attack': (640, 512, 12, 454),
    'ranged': (640, 512, 12, 455),
    'climb':  (352, 640, 12, 600),
    'ledge':  (480, 640, 16, 372),
    'turn':     (352, 640, 8, 611),
    'runstart': (640, 512, 8, 454),
    'runstop':  (640, 608, 8, 606),
}
meta = {}
for name, (fw, fh, n, stand) in SPEC.items():
    im = Image.open(SRC + name + '_sheet.png').convert('RGBA')
    s = STAND / stand
    ow, oh = round(fw * s), round(fh * s)
    strip = Image.new('RGBA', (ow * n, oh), (0, 0, 0, 0))
    cents, boxes = [], []
    for i in range(n):
        f = im.crop((i * fw, 0, (i + 1) * fw, fh)).resize((ow, oh), Image.LANCZOS)
        strip.alpha_composite(f, (i * ow, 0))
        a = f.getchannel('A').point(lambda v: 255 if v > 40 else 0)
        bb = a.getbbox()
        hist_x = a.resize((ow, 1), Image.BOX).tobytes()
        hist_y = a.resize((1, oh), Image.BOX).tobytes()
        cx = sum(x * v for x, v in enumerate(hist_x)) / max(1, sum(hist_x))
        cy = sum(y * v for y, v in enumerate(hist_y)) / max(1, sum(hist_y))
        cents.append([round(cx, 1), round(cy, 1)])
        boxes.append(list(bb))
    strip.save(OUT + name + '.webp', quality=92, method=6)
    meta[name] = {'fw': ow, 'fh': oh, 'n': n, 'scale': round(s, 4), 'cent': cents, 'box': boxes}
json.dump(meta, open(OUT + 'meta.json', 'w'))
for k, v in meta.items():
    print(k, v['fw'], v['fh'], v['n'], 'box0', v['box'][0], 'cent0', v['cent'][0])
