"""Une plantilla.html con las herramientas en un solo archivo.
herramientas.json: [{"id","nombre","descripcion","archivo","dibujo"}], archivo relativo a esta carpeta; dibujo (opcional) es un SVG de ilustraciones/.
Uso: python3 armar.py [lista.json] [salida.html]"""
import json, sys
from pathlib import Path
D = Path(__file__).resolve().parent
# Librerías de internet que se incrustan para que todo funcione sin conexión.
LIBS = {'<script src="https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"></script>': "xlsx-0.18.5.full.min.js"}
def leer(archivo):
    h = (D / archivo).read_text("utf-8")
    for tag, lib in LIBS.items():
        h = h.replace(tag, "<script>" + (D / "librerias" / lib).read_text("utf-8").replace("</script", "<\\/script") + "</script>")
    if '<script src="http' in h:
        sys.exit(archivo + ": carga una librería de internet que falta en LIBS")
    return h
lista = Path(sys.argv[1]) if len(sys.argv) > 1 else D / "herramientas.json"
salida = Path(sys.argv[2]) if len(sys.argv) > 2 else D / "herramientas_digitales.html"
ts = [{"id": t["id"], "nombre": t["nombre"], "descripcion": t["descripcion"],
       "dibujo": (D / "ilustraciones" / t.get("dibujo", "general.svg")).read_text("utf-8"),
       "html": leer(t["archivo"])} for t in json.loads(lista.read_text("utf-8"))]
datos = json.dumps(ts, ensure_ascii=False).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
marca = "/*HERRAMIENTAS*/[]"
p = (D / "plantilla.html").read_text("utf-8")
assert p.count(marca) == 1
salida.write_text(p.replace(marca, datos), "utf-8")
print(salida, len(ts), "herramientas")
