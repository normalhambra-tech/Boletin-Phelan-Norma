"""Comprueba si los enlaces de data/sitios.json siguen funcionando.

Uso (desde la carpeta del proyecto):
    python -I tools/comprobar_enlaces.py --bloque 50     comprueba los 50 siguientes aún sin revisar en este ciclo
    python -I tools/comprobar_enlaces.py --pendientes    solo dice cuántos quedan por revisar en este ciclo
    python -I tools/comprobar_enlaces.py                 comprueba todos de una vez

El ciclo es el mes de revisión (AAAA-MM). Los enlaces ya revisados se apuntan en data/partes/enlaces-estado.json;
al empezar un mes nuevo, el ciclo empieza de cero. El resultado de cada pasada se guarda en
data/partes/enlaces.json (carpeta no publicada) y se muestra un resumen en pantalla.
Clasificación:
  ok              -> responde bien (2xx/3xx).
  roto            -> 404/410, el dominio no existe o rechaza la conexión. Hay que buscar el enlace nuevo o quitarlo.
  revisar         -> 401/403/429/5xx, tiempo agotado o error de certificado. Puede ser un bloqueo a robots:
                     abrir la página para confirmarlo antes de tocar nada.
  no_verificable  -> redes sociales (Facebook, Instagram, TikTok, X, LinkedIn) que bloquean las comprobaciones
                     automáticas. Solo se tocan si una búsqueda confirma que la cuenta o la publicación ya no existe.
"""
import json, os, socket, ssl, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')
SOCIAL = ('facebook.com', 'instagram.com', 'tiktok.com', 'x.com', 'twitter.com', 'linkedin.com', 'threads.net')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'


def check(url):
    social = any(s in url.split('/')[2] for s in SOCIAL) if '://' in url else False
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,*/*', 'Accept-Language': 'es,en;q=0.8'})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return {'url': url, 'estado': 'ok', 'codigo': r.status, 'final': r.geturl()}
    except urllib.error.HTTPError as e:
        code = e.code
        if social:
            est = 'no_verificable'
        elif code in (404, 410):
            est = 'roto'
        else:
            est = 'revisar'
        return {'url': url, 'estado': est, 'codigo': code}
    except urllib.error.URLError as e:
        r = e.reason
        if social:
            est = 'no_verificable'
        elif isinstance(r, (socket.gaierror, ConnectionRefusedError)):
            est = 'roto'
        else:
            est = 'revisar'
        return {'url': url, 'estado': est, 'error': str(r)[:160]}
    except (socket.timeout, TimeoutError, ssl.SSLError, ConnectionError, OSError) as e:
        return {'url': url, 'estado': 'no_verificable' if social else 'revisar', 'error': str(e)[:160]}


def main():
    import argparse, datetime
    ap = argparse.ArgumentParser()
    ap.add_argument('--bloque', type=int, default=0)
    ap.add_argument('--pendientes', action='store_true')
    a = ap.parse_args()
    s = json.load(open(os.path.join(DATA, 'sitios.json'), encoding='utf-8'))
    todas = sorted(x['url'] for x in s['entradas'])
    os.makedirs(os.path.join(DATA, 'partes'), exist_ok=True)
    est_path = os.path.join(DATA, 'partes', 'enlaces-estado.json')
    ciclo = datetime.date.today().strftime('%Y-%m')
    estado = json.load(open(est_path, encoding='utf-8')) if os.path.exists(est_path) else {}
    if estado.get('ciclo') != ciclo:
        estado = {'ciclo': ciclo, 'comprobadas': []}
    hechas = set(estado['comprobadas'])
    pendientes = [u for u in todas if u not in hechas]
    if a.pendientes:
        print(f'Ciclo {ciclo}: {len(todas) - len(pendientes)} revisados, {len(pendientes)} pendientes de {len(todas)}')
        return
    urls = pendientes[:a.bloque] if a.bloque else todas
    if not urls:
        print(f'Ciclo {ciclo}: todos los enlaces ya están revisados. Nada que hacer.')
        return
    with ThreadPoolExecutor(max_workers=12) as ex:
        res = list(ex.map(check, urls))
    names = {x['url']: x['name'] for x in s['entradas']}
    for r in res:
        r['name'] = names[r['url']]
    out = os.path.join(DATA, 'partes', 'enlaces.json')
    open(out, 'w', encoding='utf-8').write(json.dumps(res, ensure_ascii=False, indent=1))
    estado['comprobadas'] = sorted(hechas | set(urls))
    open(est_path, 'w', encoding='utf-8').write(json.dumps(estado, ensure_ascii=False))
    quedan = len([u for u in todas if u not in set(estado['comprobadas'])])
    print(f'Ciclo {ciclo}: revisados en esta pasada {len(urls)}; quedan {quedan} de {len(todas)}')
    cuenta = {}
    for r in res:
        cuenta[r['estado']] = cuenta.get(r['estado'], 0) + 1
    print('Total', len(res), cuenta)
    for est in ('roto', 'revisar'):
        print('\n==', est.upper(), '==')
        for r in res:
            if r['estado'] == est:
                print(f"- {r['name']} | {r['url']} | {r.get('codigo') or r.get('error')}")
    print('\nDetalle en', out)


if __name__ == '__main__':
    main()
