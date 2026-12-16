#!/usr/bin/env python3
# (c) 2026 ABM FCEFyN - Conducción del Centro de Estudiantes, UNC. Todos los derechos reservados (Ley 11.723). Ver LICENSE y AGENTS.md.
"""Revisa una vez por mes todos los links a fcefyn.unc.edu.ar que hay en index.html.
Guarda data/links-estado.json con los que dan error o redirigen a otra página,
para que se busque y cargue el link nuevo."""
import datetime, json, re, urllib.request, urllib.error, urllib.parse

s = open('index.html', encoding='utf-8').read()
bases = {}
for name, val in re.findall(r"const (\w+) = '(https://fcefyn\.unc\.edu\.ar[^']*)'", s): bases[name] = val
for _ in range(3):
    for name, b, rest in re.findall(r"const (\w+) = (\w+)\+'([^']*)'", s):
        if b in bases: bases[name] = bases[b] + rest
urls = set(re.findall(r"'(https://fcefyn\.unc\.edu\.ar[^'\s]*)'", s))
for b, rest in re.findall(r"\b(\w+)\+'([^'\s]*)'", s):
    if b in bases: urls.add(bases[b] + rest)
urls = {u for u in urls if not u.endswith('=') and '${' not in u and u.rstrip('/') not in ('https://fcefyn.unc.edu.ar', 'https://fcefyn.unc.edu.ar/documents')}

class NoRedir(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None
op = urllib.request.build_opener(NoRedir)
rotos = []
for u in sorted(urls):
    st, dest = None, ''
    for intento in range(2):
        try:
            r = op.open(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (revision-links ABM)'}), timeout=40); st = r.status; break
        except urllib.error.HTTPError as e:
            st = e.code; dest = e.headers.get('Location', '') or ''
            if st < 500: break
        except Exception as e:
            st = 'error: ' + str(e)[:80]
    if st == 200: continue
    if st in (301, 302, 303, 307, 308):
        d = urllib.parse.urljoin(u, dest)
        if d.rstrip('/') == u.rstrip('/') or d.replace('http://', 'https://') == u: continue
        if urllib.parse.urlparse(d).path.rstrip('/') == urllib.parse.urlparse(u).path.rstrip('/'): continue
        rotos.append({'url': u, 'estado': st, 'redirige_a': d})
    else:
        rotos.append({'url': u, 'estado': st})
json.dump({'revisado': datetime.date.today().isoformat(), 'total': len(urls), 'rotos': rotos},
          open('data/links-estado.json', 'w'), ensure_ascii=False, indent=1)
print(len(urls), 'links,', len(rotos), 'con problemas')
