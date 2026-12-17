#!/usr/bin/env python3
"""Descarga los GIF oficiales de Puertos del Estado (Mediterráneo), separa los fotogramas y los guarda como JPEG
en la carpeta de salida (por defecto site/mapas) con un meta.json. Solo usa la librería Pillow."""
import io, json, os, sys, urllib.request, email.utils, datetime
from PIL import Image, ImageSequence

BASE = 'https://static.puertos.es/pred_simplificada/Predolas/Mapas/Med/'
FUENTES = {'hs': BASE + 'anhs.gif', 'ws': BASE + 'anws.gif'}      # hs = olas, ws = viento (25 fotogramas, uno cada 3 h)
OUT = sys.argv[1] if len(sys.argv) > 1 else 'site/mapas'

def descargar(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (mapas-personales)'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(), r.headers.get('Last-Modified')

def main():
    os.makedirs(OUT, exist_ok=True)
    meta = {'lm': {}, 'n': {}, 'gen': datetime.datetime.utcnow().isoformat() + 'Z'}
    for k, url in FUENTES.items():
        data, lm = descargar(url)
        meta['lm'][k] = lm
        im = Image.open(io.BytesIO(data)); n = 0
        for i, fr in enumerate(ImageSequence.Iterator(im)):
            rgb = Image.new('RGB', fr.size, (255, 255, 255))
            f = fr.convert('RGBA'); rgb.paste(f, mask=f.split()[3])
            rgb.save(os.path.join(OUT, '%s_%02d.jpg' % (k, i)), 'JPEG', quality=80, optimize=True); n = i + 1
        meta['n'][k] = n
        print(k, n, 'fotogramas', lm)
    meta['gid'] = (meta['lm'].get('hs') or '') + '|' + (meta['lm'].get('ws') or '')
    json.dump(meta, open(os.path.join(OUT, 'meta.json'), 'w'))

if __name__ == '__main__':
    main()
