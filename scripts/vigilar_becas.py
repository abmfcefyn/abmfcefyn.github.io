#!/usr/bin/env python3
# (c) 2026 ABM FCEFyN - Conducción del Centro de Estudiantes, UNC. Todos los derechos reservados (Ley 11.723). Ver LICENSE y AGENTS.md.
"""Revisa cada 15 días las páginas de Becas y oportunidades y anota cuáles cambiaron.
Lo corre GitHub Actions (.github/workflows/vigilar-becas.yml) y guarda data/becas-estado.json,
que la página usa para mostrar el aviso "Actualizado" y las nuevas convocatorias."""
import datetime, hashlib, html, json, re, sys, urllib.request
from html.parser import HTMLParser

F = 'https://fcefyn.unc.edu.ar'
PAGINAS = {
  'becas-unc': F + '/facultad/secretarias/asuntos-estudiantiles/noticias-asuntos-estudiantiles/becas-estudiantiles-2026/',
  'progresar': 'https://www.argentina.gob.ar/inscribirse-en-becas-progresar',
  'belgrano': 'https://argentina.gob.ar/becas-manuel-belgrano',
  'empleo': F + '/facultad/secretarias/secretaria-de-graduados/portal-de-empleo/',
  'pasantias': F + '/facultad/secretarias/extension/pasantias-rentadas/',
  'pps': F + '/facultad/secretarias/extension/practica-profesional-supervisada/',
  'ayud-docencia': F + '/facultad/secretarias/asuntos-estudiantiles/llamado-seleccion-de-practicantes-en-docencia-de-pregrado/',
  'ayud-investigacion': F + '/facultad/secretarias/investigacion-y-desarrollo/ayudantias-de-investigacion/',
  'ayud-rentadas': F + '/facultad/secretarias/academica/llamados-a-seleccion-interna-para-estudiantes/',
}
# Listados de noticias donde aparecen convocatorias nuevas
LISTADOS = [
  F + '/facultad/secretarias/asuntos-estudiantiles/noticias-asuntos-estudiantiles/',
  F + '/facultad/secretarias/academica/noticias/',
  F + '/facultad/secretarias/extension/noticias-extension/',
]
CLAVE = re.compile(r'beca|convocatoria|pasant|ayudant|llamado|practicante|pps|progresar|belgrano|inscripci', re.I)

class Texto(HTMLParser):
    SALTAR = {'script', 'style', 'noscript', 'nav', 'header', 'footer', 'form', 'svg', 'aside'}
    def __init__(self):
        super().__init__(); self.prof = 0; self.partes = []; self.links = []; self._a = None
    def handle_starttag(self, tag, attrs):
        if tag in self.SALTAR: self.prof += 1
        if tag == 'a': self._a = [dict(attrs).get('href', ''), '']
    def handle_endtag(self, tag):
        if tag in self.SALTAR and self.prof: self.prof -= 1
        if tag == 'a' and self._a: self.links.append(self._a); self._a = None
    def handle_data(self, d):
        if self._a is not None: self._a[1] += d
        if not self.prof: self.partes.append(d)

def bajar(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; vigilante-becas)'})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode('utf-8', 'replace')

def texto(h):
    m = re.search(r'<main\b.*?</main>', h, re.S | re.I)
    p = Texto(); p.feed(m.group(0) if m else h)
    t = html.unescape(' '.join(p.partes))
    t = re.sub(r'\d{1,2}:\d{2}', '', t)            # horas de publicación/edición
    return re.sub(r'\s+', ' ', t).strip(), p.links

def main():
    hoy = datetime.date.today().isoformat()
    try: est = json.load(open('data/becas-estado.json'))
    except Exception: est = {'paginas': {}, 'convocatorias': []}
    primera = not est.get('paginas')
    for k, url in PAGINAS.items():
        p = est['paginas'].setdefault(k, {'url': url})
        p['url'] = url
        try:
            t, _ = texto(bajar(url)); h = hashlib.sha256(t.encode()).hexdigest()
            if p.get('hash') and p['hash'] != h: p['cambio'] = hoy
            p['hash'] = h; p['revisado'] = hoy; p.pop('error', None)
        except Exception as e:
            p['error'] = str(e)[:200]; print('ERROR', k, e, file=sys.stderr)
    vistas = {c['url'] for c in est['convocatorias']}
    for lst in LISTADOS:
        try:
            _, links = texto(bajar(lst))
        except Exception as e:
            print('ERROR listado', lst, e, file=sys.stderr); continue
        for href, tit in links:
            tit = re.sub(r'\s+', ' ', tit).strip()
            if not href or len(tit) < 12 or not CLAVE.search(tit): continue
            url = href if href.startswith('http') else F + href if href.startswith('/') else ''
            if not url.startswith(F) or url.rstrip('/') == lst.rstrip('/') or url in vistas: continue
            vistas.add(url)
            est['convocatorias'].append({'titulo': tit[:160], 'url': url, 'visto': None if primera else hoy})
    est['convocatorias'] = est['convocatorias'][-80:]
    est['revisado'] = hoy
    json.dump(est, open('data/becas-estado.json', 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
