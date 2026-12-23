#!/usr/bin/env python3
"""Genera el sitio web del libro a partir de libro/ y laboratorios/.

Uso:  python3 sitio/construir.py [carpeta_de_salida]     (por defecto: _sitio)
Necesita pandoc, beautifulsoup4 y pillow.
"""
import hashlib, re, shutil, subprocess, sys, zipfile
from html import escape
from pathlib import Path
from bs4 import BeautifulSoup
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
SAL = Path(sys.argv[1] if len(sys.argv) > 1 else RAIZ / "_sitio").resolve()
URL = "https://mangrovex.github.io/que-funcione-de-verdad/"
REPO = "https://github.com/mangrovex/que-funcione-de-verdad"
CC = "https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es"
TIT = "Que funcione de verdad"
# Cambia cuando cambian el estilo o el código, para que nadie vea una versión guardada.
VER = hashlib.sha1(b"".join((RAIZ / "sitio" / f).read_bytes() for f in ("estilo.css", "sitio.js"))).hexdigest()[:8]

PARTES = [
    ("Entender", "Qué problema vale la pena resolver, y para quién.", range(1, 6)),
    ("Dar forma", "De la información ordenada a algo que se puede tocar.", range(6, 10)),
    ("Comprobar", "Probar con personas, medir y mejorar.", range(10, 13)),
    ("Sostener", "El oficio, el equipo y las herramientas de hoy.", range(13, 16)),
]
RESUMEN = {
    1: "Un módulo cumple toda la especificación y los vendedores vuelven a WhatsApp.",
    2: "Cinco planos para saber en qué nivel está un problema.",
    3: "Cómo escribir una hipótesis antes de aceptar una solución.",
    4: "Una mañana en camioneta enseña más que cinco meses de reuniones.",
    5: "Personas, escenarios y mapas para llevar a Rosa a la reunión.",
    6: "Cuando la bodega dice «adhesivo» y el cliente dice «la pega azul».",
    7: "Bocetos y wireframes: preguntas dibujadas que cuestan poco.",
    8: "Jerarquía, contraste y accesibilidad para que la pantalla se entienda.",
    9: "Prototipos de papel, de mentira y de código.",
    10: "Cómo probar con cinco personas y resistir las ganas de intervenir.",
    11: "Qué cifras sirven para decidir y cuáles solo quedan bien.",
    12: "Qué hacer con lo que aparece cuando la gente empieza a usarlo.",
    13: "UX sin departamento de UX: ciclos, entregas y cómo convencer.",
    14: "Qué pedir a cada asistente, qué revisar y qué no compartir.",
    15: "Las herramientas envejecieron. Las personas, casi nada.",
}

def pagina(titulo, desc, ruta, cuerpo, base, cap="", clase=""):
    canon = URL + ruta
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(titulo)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="author" content="Manuel Vega Ulloa">
<meta name="theme-color" content="#0e2240">
<link rel="canonical" href="{canon}">
<link rel="icon" href="{base}icono.svg" type="image/svg+xml">
<link rel="license" href="{CC}">
<meta property="og:type" content="{'article' if cap else 'book'}">
<meta property="og:locale" content="es_EC">
<meta property="og:title" content="{escape(titulo)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{URL}compartir.png">
<meta property="og:image:alt" content="Portada del libro {TIT}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{base}fuentes/poppins-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}estilo.css?v={VER}">
<script src="{base}sitio.js?v={VER}" defer></script>
</head>
<body{f' data-cap="{cap}"' if cap else ''}{f' class="{clase}"' if clase else ''}>
<a class="saltar" href="#contenido">Ir al contenido</a>
<header class="barra oscuro">
<a class="marca" href="{base}">{TIT}</a>
<a href="{base}#capitulos">Capítulos</a>
<a href="{base}#laboratorios">Laboratorios</a>
<a class="opc" href="{base}que-funcione-de-verdad.pdf">PDF</a>
<a class="opc" href="{REPO}">GitHub</a>
</header>
{cuerpo}
<footer class="pie oscuro">
<p>© 2026 Manuel Vega Ulloa. Libro, ilustraciones y laboratorios bajo licencia <a href="{CC}">CC BY-NC-SA 4.0</a>: puedes copiarlos y adaptarlos si citas al autor, no los vendes y compartes con la misma licencia. <a href="{base}libro/18-fuentes-y-creditos.html">Fuentes y créditos</a>.</p>
<p>Distribuidora El Estero, sus personajes y sus cifras son inventados. <a href="https://mangrovex.github.io/">Más proyectos de mangrovex</a>.</p>
</footer>
</body>
</html>
'''

if SAL.exists():
    shutil.rmtree(SAL)
(SAL / "libro").mkdir(parents=True)
shutil.copytree(RAIZ / "libro/img", SAL / "libro/img")
shutil.copytree(RAIZ / "laboratorios", SAL / "laboratorios")
shutil.copytree(RAIZ / "sitio/fuentes", SAL / "fuentes")
for f in ("estilo.css", "sitio.js", "icono.svg", "compartir.png"):
    shutil.copy(RAIZ / "sitio" / f, SAL / f)
shutil.copy(RAIZ / "que-funcione-de-verdad.pdf", SAL)
(SAL / ".nojekyll").touch()
with zipfile.ZipFile(SAL / "laboratorios.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted((RAIZ / "laboratorios").iterdir()):
        z.write(f, "laboratorios/" + f.name)
ARCH = {f.name for f in (RAIZ / "laboratorios").iterdir()}

caps, labs = [], []
for md in sorted((RAIZ / "libro").glob("*.md")):
    txt = md.read_text(encoding="utf-8").rsplit("\n---\n", 1)[0]
    html = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "--wrap=none"], input=txt, capture_output=True, text=True, check=True).stdout
    caps.append((md.stem, BeautifulSoup(html, "html.parser")))

def nombre(s):
    return s.h1.get_text()

titulos = [nombre(s) for _, s in caps]
for i, (stem, s) in enumerate(caps):
    n = int(stem[:2]); es_cap = 1 <= n <= 15
    h1 = s.h1; completo = titulos[i]
    if es_cap:
        a, b = completo.split(". ", 1); h1.clear()
        sp = s.new_tag("span"); sp.string = a; h1.append(sp); h1.append(b)
    for p in s.find_all("p"):
        im = p.find("img")
        if not im or p.get_text(strip=True): continue
        f = im["src"]; w, h = Image.open(RAIZ / "libro" / f).size
        im["width"], im["height"] = w, h
        fig = s.new_tag("figure"); apertura = re.search(r"cap\d\d\.png$", f)
        if apertura: fig["class"] = "apertura"
        else:
            im["loading"] = "lazy"
            sig = p.find_next_sibling()
            # pie: párrafo en cursiva, o la línea suelta que acompaña a las imágenes del libro
            if sig and sig.name == "p" and ((sig.em and sig.em.get_text() == sig.get_text()) or f.split("/")[-1] in ("boceto.png", "doce-defectos.png", "grises-y-diseno.png")):
                fc = s.new_tag("figcaption"); fc.string = sig.get_text(); sig.extract()
            else: fc = None
            d = s.new_tag("div"); d["class"] = "diagrama" if w == 1344 else "imagen"
            if w == 1344: d["tabindex"] = "0"; d["role"] = "group"; d["aria-label"] = im["alt"]
        p.insert_before(fig); im.extract(); p.extract()
        if apertura: fig.append(im)
        else:
            d.append(im); fig.append(d)
            if fc: fig.append(fc)
    for t in s.find_all("table"):
        t.attrs = {}
        for c in t.find_all("colgroup"): c.decompose()
        t.wrap(s.new_tag("div", attrs={"class": "tabla"}))
        for th in t.find_all("th"): th.attrs = {"scope": "col"}
    for c in s.find_all("code"):
        if c.get_text() in ARCH and not c.find_parent("a") and not c.find_parent("blockquote"):
            c.wrap(s.new_tag("a", href="../laboratorios/" + c.get_text()))
    for inp in s.find_all("input", type="checkbox"):
        if inp.has_attr("disabled"): del inp["disabled"]
        ul = inp.find_parent("ul"); ul["class"] = "tareas"
        if not inp.find_parent("label"):
            li = inp.find_parent("li"); lb = s.new_tag("label")
            for x in list(li.contents): lb.append(x.extract())
            li.append(lb)
    # laboratorios y peticiones
    for h2 in s.find_all("h2"):
        t = h2.get_text(); hermanos = []
        x = h2.next_sibling
        while x is not None and getattr(x, "name", None) != "h2": hermanos.append(x); x = x.next_sibling
        es_lab = t.startswith("Laboratorio "); pide = es_lab or t.startswith("Anexo H")
        for y in hermanos:
            if getattr(y, "name", None) == "blockquote" and (pide or (n == 14 and len(y.get_text()) > 200)):
                caja = y.wrap(s.new_tag("div", attrs={"class": "peticion"}))
                b = s.new_tag("button", type="button"); b.string = "Copiar petición"; caja.append(b)
                hermanos[hermanos.index(y)] = caja
        if es_lab:
            sec = s.new_tag("section", attrs={"class": "lab"}); h2.insert_before(sec); sec.append(h2.extract())
            for y in hermanos: sec.append(y.extract())
            labs.append((t.split(". ", 1)[1], f"libro/{stem}.html#{h2['id']}"))
    ids = [(h["id"], h.get_text()) for h in s.find_all("h2")]
    lis = "".join(f'<li><a href="#{a}">{escape(b)}</a></li>' for a, b in ids)
    indice = f'''<nav class="indice" aria-label="En esta página"><p>En esta página</p><ol>{lis}</ol></nav>
<details class="indice"><summary>En esta página</summary><ol>{lis}</ol></details>''' if ids else ""
    nav = '<nav class="paso" aria-label="Capítulo anterior y siguiente">'
    if i: nav += f'<a class="ant" href="{caps[i-1][0]}.html"><small>Anterior</small>{escape(titulos[i-1])}</a>'
    if i + 1 < len(caps): nav += f'<a class="sig" href="{caps[i+1][0]}.html"><small>Siguiente</small>{escape(titulos[i+1])}</a>'
    nav += "</nav>"
    p1 = next((p.get_text() for p in s.find_all("p") if len(p.get_text()) > 60), completo)
    desc = RESUMEN.get(n) or (p1[:150].rsplit(" ", 1)[0] + "…")
    if ids: idx1, idx2 = indice.split("\n", 1)
    else: idx1 = idx2 = ""
    cuerpo = f'<main class="lectura" id="contenido">{idx1}<article class="capitulo">{str(s).replace("</h1>", "</h1>" + idx2, 1)}{nav}</article></main>'
    (SAL / f"libro/{stem}.html").write_text(pagina(f"{completo} | {TIT}", desc, f"libro/{stem}.html", cuerpo, "../", f"{n:02d}" if es_cap else ""), encoding="utf-8")

assert len(labs) == 10, labs
# Portada
porcap = {int(st[:2]): (st, titulos[i]) for i, (st, _) in enumerate(caps)}
partes = ""
for nom, sub, rango in PARTES:
    lis = "".join(f'<li data-cap="{k:02d}"><div class="tramo"><a href="libro/{porcap[k][0]}.html"><h3><span class="num">{k}</span>{escape(porcap[k][1].split(". ",1)[1])}</h3></a><p>{escape(RESUMEN[k])}</p><span class="leido">Leído</span></div></li>' for k in rango)
    partes += f'<div class="parte"><div><h2>{nom}</h2><p>{sub}</p></div><ol>{lis}</ol></div>'
antes = caps[0][1]
filas = [[td.get_text() for td in tr.find_all("td")] for tr in antes.find("table").find_all("tr")[1:]]
tl = "".join(f'<tr><td><a href="{labs[k][1]}">{escape(labs[k][0])}</a></td><td>{f[2] if f[2] != "Ambos" else "ChatGPT y Codex"}</td><td>{f[3]}</td></tr>' for k, f in enumerate(filas))
desc = "Libro gratuito en español sobre experiencia de usuario (UX), con diez laboratorios para practicar con ChatGPT y Codex. Por Manuel Vega Ulloa."
home = f'''<main id="contenido">
<section class="portada oscuro">
<h1>Que funcione <span>de verdad</span></h1>
<p class="entrada">Hay sistemas que cumplen todas las especificaciones y que nadie quiere usar. Este libro de Manuel Vega Ulloa trata de esa distancia: experiencia de usuario, de la primera conversación a la mejora continua.</p>
<div class="acciones"><a class="boton" id="seguir" href="libro/00-antes-de-empezar.html">Empezar a leer</a><a class="boton hueco" href="que-funcione-de-verdad.pdf">Descargar PDF (80 páginas)</a></div>
</section>
<section class="recorrido oscuro" id="capitulos" aria-label="Capítulos">
<div class="codo" aria-hidden="true"></div>
<div style="position:relative"><div class="tubo" aria-hidden="true"></div>{partes}</div>
<div class="fin"><svg viewBox="0 0 150 130" aria-hidden="true"><circle cx="75" cy="34" r="30" fill="#f6f1e4"/><path d="M4 130a71 58 0 0 1 142 0z" fill="#f6f1e4"/></svg><div><p id="cuenta"></p><button id="olvidar" type="button" hidden>Borrar mi avance</button></div></div>
</section>
<section class="banda" id="prueba">
<div class="prueba">
<div><h2>Toma el pedido de Don Julio</h2>
<blockquote>«Ponme lo de siempre, pero sin la pega azul, y dame dos cajas del codo de media.»</blockquote>
<p>Toma el pedido en la segunda pantalla. Si queda bien, el total es de 80,65 dólares.</p>
<p>Después intenta agregar una brocha en cada una y fíjate en qué momento dudas. La primera tiene doce defectos puestos a propósito: son el <a href="{labs[6][1]}">laboratorio 7</a>.</p></div>
<figure><figcaption><b>La que nadie quiere usar</b>Busca solo por código interno.</figcaption><iframe src="laboratorios/prototipo_con_defectos.html" title="Prototipo con doce defectos" loading="lazy"></iframe></figure>
<figure><figcaption><b>La que funciona de verdad</b>Entiende apodos y muestra la unidad.</figcaption><iframe src="laboratorios/prototipo_referencia.html#color" title="Prototipo de referencia" loading="lazy"></iframe></figure>
</div>
</section>
<section class="banda labs" id="laboratorios">
<h2>Diez laboratorios con ChatGPT y Codex</h2>
<p class="intro">Cada uno trae las peticiones listas para copiar y una forma de saber si salió bien. Primero lo intentas tú; después entra el asistente. Todos los datos son ficticios.</p>
<div class="tabla"><table><thead><tr><th scope="col">Laboratorio</th><th scope="col">Asistente</th><th scope="col">Tiempo</th></tr></thead><tbody>{tl}</tbody></table></div>
<div class="acciones"><a class="boton" href="laboratorios.zip">Descargar los archivos (ZIP)</a></div>
</section>
<section class="banda libro">
<img src="libro/img/portada.png" width="1600" height="2200" loading="lazy" alt="Portada de Que funcione de verdad: una tubería punteada se vuelve sólida y llega hasta una persona">
<div><h2>Para copiar y usar mañana</h2>
<p class="intro">El libro termina con plantillas de entrevista, de prueba de usabilidad y de métricas, una semana de UX sin presupuesto y un glosario.</p>
<ul><li><a href="libro/16-anexos-plantillas.html">Plantillas y anexos</a></li><li><a href="libro/17-glosario.html">Glosario</a></li><li><a href="libro/18-fuentes-y-creditos.html">Fuentes y créditos</a></li><li><a href="{REPO}">Código y textos en GitHub</a></li></ul></div>
</section>
</main>'''
(SAL / "index.html").write_text(pagina(f"{TIT}: libro de UX con laboratorios de ChatGPT y Codex", desc, "", home, ""), encoding="utf-8")
E404 = f'<main class="lectura" id="contenido"><article class="capitulo"><h1>Esta página no existe</h1><p>Puede que el enlace tenga un error. Todos los capítulos están en el <a href="{URL}#capitulos">índice del libro</a>.</p></article></main>'
(SAL / "404.html").write_text(pagina(f"Página no encontrada | {TIT}", "Página no encontrada", "404.html", E404, "/que-funcione-de-verdad/"), encoding="utf-8")
rutas = [""] + [f"libro/{st}.html" for st, _ in caps]
(SAL / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{URL}{r}</loc></url>" for r in rutas) + "</urlset>\n")
print("Sitio listo en", SAL, "·", len(rutas), "páginas")
