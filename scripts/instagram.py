#!/usr/bin/env python3
# (c) 2026 ABM FCEFyN - Conducción del Centro de Estudiantes, UNC. Todos los derechos reservados (Ley 11.723). Ver LICENSE y AGENTS.md.
"""Trae las últimas publicaciones de Instagram del centro para el inicio de la web.

Lee el feed JSON de Behold (behold.so, conectado a @abm_fcefyn) cuya dirección
está en la variable BEHOLD_FEED, baja una imagen chica de cada publicación a
img/ig/ y escribe data/instagram.json. La web solo lee esos archivos propios,
así que las visitas no gastan el cupo del plan gratis de Behold.
"""
import json, os, pathlib, sys, urllib.request

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DATOS = RAIZ / 'data' / 'instagram.json'
IMGS = RAIZ / 'img' / 'ig'
CANT = 6


def bajar(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'abmfcefyn-web'})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read()


def main():
    feed = os.environ.get('BEHOLD_FEED', '').strip()
    if not feed:
        print('Sin BEHOLD_FEED: no hay nada para actualizar.')
        return
    d = json.loads(bajar(feed))
    posts = []
    IMGS.mkdir(parents=True, exist_ok=True)
    for p in d.get('posts', []):
        if len(posts) == CANT:
            break
        tam = p.get('sizes') or {}
        img = tam.get('medium') or tam.get('small') or tam.get('large')
        if not img or not img.get('mediaUrl'):
            continue
        pid = ''.join(c for c in str(p['id']) if c.isalnum())
        dest = IMGS / f'{pid}.webp'
        if not dest.exists():
            dest.write_bytes(bajar(img['mediaUrl']))
        posts.append({
            'u': p.get('permalink', 'https://www.instagram.com/abm_fcefyn/'),
            'img': f'img/ig/{pid}.webp',
            'w': img.get('width'), 'h': img.get('height'),
            'tipo': p.get('mediaType', 'IMAGE'),
            'texto': (p.get('prunedCaption') or p.get('caption') or '')[:300],
            'fecha': p.get('timestamp', ''),
        })
    if not posts:
        print('El feed no trajo publicaciones: dejo lo que había.')
        return
    usadas = {pathlib.Path(x['img']).name for x in posts}
    for f in IMGS.glob('*.webp'):
        if f.name not in usadas:
            f.unlink()
    nuevo = {'cuenta': d.get('username', 'abm_fcefyn'), 'posts': posts}
    viejo = json.loads(DATOS.read_text(encoding='utf-8')) if DATOS.exists() else None
    if viejo != nuevo:
        DATOS.write_text(json.dumps(nuevo, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print(f'Actualizado: {len(posts)} publicaciones.')
    else:
        print('Sin cambios.')


if __name__ == '__main__':
    sys.exit(main())
