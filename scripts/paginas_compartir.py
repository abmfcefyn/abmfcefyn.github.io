#!/usr/bin/env python3
# (c) 2026 ABM FCEFyN - Conducción del Centro de Estudiantes, UNC. Todos los derechos reservados (Ley 11.723). Ver LICENSE y AGENTS.md.
"""Genera una página real por sección (abmfcefyn.github.io/<seccion>/).

Cada página es una copia de index.html que arranca directo en su sección
(window.ABM_START) y trae su propio título, descripción, link canónico y vista
previa para WhatsApp e Instagram. Así Google puede mostrar cada sección por
separado y los links cortos se comparten con su imagen.

Uso: python3 scripts/paginas_compartir.py   (lee data/paginas.json)
- Se corre solo con cada cambio en main (.github/workflows/paginas.yml), así que
  alcanza con editar index.html o data/paginas.json.
- Para sumar una página: agregala a data/paginas.json (path, hash, t, d, img y,
  si querés, gt/gd = título y descripción para Google) y sumá la entrada en
  LINDOS de index.html.
- También rearma sitemap.xml y 404.html (página de error con el buscador).
Imágenes: img/og/<img>.jpg (1200x630).
"""
import datetime, html, json, os, re

BASE = 'https://abmfcefyn.github.io'
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def meta(s, attr, key, valor):
    pat = re.compile(r'<meta %s="%s" content="[^"]*">' % (attr, re.escape(key)))
    assert pat.search(s), key
    return pat.sub(lambda m: '<meta %s="%s" content="%s">' % (attr, key, valor), s, count=1)


def pagina(base_html, p):
    e = lambda v: html.escape(str(v), quote=True)
    url = f"{BASE}/{p['path']}/"
    canon = f"{BASE}/{p['canon']}/" if p.get('canon') else url
    gt, gd = p.get('gt') or p['t'], p.get('gd') or p['d']
    s = base_html
    s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(gt)} · ABM FCEFyN</title>', s, count=1)
    s = meta(s, 'name', 'description', e(gd))
    s = re.sub(r'<link rel="canonical" href="[^"]*">', lambda m: f'<link rel="canonical" href="{canon}">', s, count=1)
    s = meta(s, 'property', 'og:title', e(p['t']))
    s = meta(s, 'property', 'og:description', e(p['d']))
    s = meta(s, 'property', 'og:url', url)
    s = meta(s, 'property', 'og:image', f"{BASE}/img/og/{p['img']}.jpg")
    arranque = ('<base href="/">\n<script>window.ABM_START=%s;</script>' % json.dumps(p['hash']))
    assert '<!--BASE-->' in s
    s = s.replace('<!--BASE-->', arranque, 1)
    return s


def main():
    base_html = open(os.path.join(RAIZ, 'index.html'), encoding='utf-8').read()
    pags = json.load(open(os.path.join(RAIZ, 'data', 'paginas.json'), encoding='utf-8'))
    for p in pags:
        carpeta = os.path.join(RAIZ, *p['path'].split('/'))
        os.makedirs(carpeta, exist_ok=True)
        with open(os.path.join(carpeta, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(pagina(base_html, p))
    # 404.html: GitHub Pages la muestra cuando alguien entra a un link que no existe
    nf = pagina(base_html, {'path': '', 'hash': 'no-encontrada', 't': 'Página no encontrada', 'd': 'Buscá lo que necesitás en la web del Centro de Estudiantes.', 'img': 'inicio'})
    nf = nf.replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex">', 1)
    nf = re.sub(r'<link rel="canonical" href="[^"]*">\n?', '', nf, count=1)
    with open(os.path.join(RAIZ, '404.html'), 'w', encoding='utf-8') as f:
        f.write(nf)
    urls = [f'{BASE}/'] + [f"{BASE}/{p['path']}/" for p in pags if not p.get('canon')]
    with open(os.path.join(RAIZ, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u in urls:
            f.write(f'  <url>\n    <loc>{u}</loc>\n  </url>\n')
        f.write('</urlset>\n')
    print(f'{len(pags)} páginas generadas, {len(urls)} en sitemap.xml')


if __name__ == '__main__':
    main()
