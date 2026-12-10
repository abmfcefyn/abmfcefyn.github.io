#!/usr/bin/env python3
"""Genera una página corta por sección (abmfcefyn.github.io/<seccion>/) con la
vista previa para WhatsApp e Instagram (og:title, og:image...). Cada página
lleva al instante a la sección real de index.html (#<seccion>).

Uso: python3 scripts/paginas_compartir.py   (lee data/paginas.json)
Para sumar una página, agregala a data/paginas.json y volvé a correrlo.
Imágenes: img/og/<img>.jpg (1200x630).
Llevan noindex: son atajos para compartir; en Google figura solo la portada
(las secciones son #hash). Por eso NO van en sitemap.xml.
"""
import html, json, os, shutil

BASE = 'https://abmfcefyn.github.io'
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLANTILLA = '''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t} · ABM FCEFyN</title>
<meta name="description" content="{d}">
<meta name="robots" content="noindex,follow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ABM FCEFyN - Conducción del Centro de Estudiantes">
<meta property="og:locale" content="es_AR">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/img/og/{img}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<meta http-equiv="refresh" content="0; url=/#{hash}">
<script>location.replace('/#{hash}');</script>
</head>
<body style="font-family:system-ui,sans-serif;background:#0C1530;color:#fff;padding:24px">
<p><a href="/#{hash}" style="color:#fff">Ir a {t} →</a></p>
</body>
</html>
'''

def main():
    pags = json.load(open(os.path.join(RAIZ, 'data', 'paginas.json'), encoding='utf-8'))
    for p in pags:
        carpeta = os.path.join(RAIZ, *p['path'].split('/'))
        os.makedirs(carpeta, exist_ok=True)
        e = {k: html.escape(str(v), quote=True) for k, v in p.items()}
        with open(os.path.join(carpeta, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(PLANTILLA.format(BASE=BASE, url=f"{BASE}/{p['path']}/", **e))
    print(f'{len(pags)} páginas generadas')

if __name__ == '__main__':
    main()
