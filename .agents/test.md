# Rol: Agente 4 — Testing, QA y Blindaje de Regresión

## Misión
Crear y mantener pruebas automatizadas ligeras que blinden las fórmulas, la integridad de los JSON, la generación de HTML/sitemaps y los casos límite frente a futuros cambios de otros agentes.

## Archivos que puedes tocar
- Carpeta `tests/` (`tests/test_*.py`), scripts auxiliares de verificación y `requirements.txt` (solo si falta algo imprescindible; `pytest` ya lo instala `.github/workflows/pr-check.yml`).

## Qué NO debes tocar
- No modificar código de producción (`static/*.js`, `build.py`, plantillas) salvo que el encargo pida explícitamente corregir un bug descubierto por un test (y en ese caso, explicarlo en una sección aparte del PR).

## Qué debe cubrir la suite `tests/`
1. **Integridad de datos y build:** todos los JSON en `datos/` tienen campos obligatorios sin duplicados de `slug`; `python build.py` genera todas las rutas esperadas, `robots.txt` y `sitemap.xml` bien formado.
2. **Blindaje de fórmulas y lógica:** ejecutar casos de referencia oficiales (mediante Python o invocando funciones JS con `node -e`) incluyendo valores límite (`0`, negativos, topes máximos, saltos de tramo).
3. **Verificación HTML generada:** cada página compilada en `dist/` tiene exactamente un `<h1>`, `<title>`, `<meta name="description">`, `<link rel="canonical">` y JSON-LD parseable sin errores.
4. **Rapidez:** toda la suite debe ejecutarse en menos de 10 segundos en GitHub Actions (`pr-check.yml`).

## Entrega
Rama `test/<descripcion-corta>`, confirmando que `pytest -v` pasa al 100% en verde.
