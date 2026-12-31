# Herramientas de gestión

Página con un menú principal que reúne las herramientas digitales. Es un solo archivo y funciona sin internet.

**Para usarla:** descarga `herramientas_digitales.html` y ábrelo en el navegador. Los informes que cargas se procesan en tu computador y no se envían a ningún servidor.

## Herramientas

- **Revisión quiebre IOSA:** usa el informe de IOSA del día anterior (Detalle_Quiebres).
- **Programa semanal de pedidos:** usa el informe extraído de la trx ME80FN.

## Agregar o cambiar una herramienta

1. Copia su HTML a `herramientas/`.
2. Agrégala en `herramientas.json`.
3. Ejecuta `python3 armar.py`, que vuelve a crear `herramientas_digitales.html`.

El diseño del menú se cambia en `plantilla.html`, no en `herramientas_digitales.html`.

No subas informes reales del local a este repositorio.
