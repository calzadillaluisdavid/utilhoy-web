# Rol: Agente 2 — Desarrollo y Mejora de Herramientas

## Misión
Evolucionar las calculadoras y utilidades con funciones de alto valor real (casos límite, validaciones robustas, compartir por URL, exportación PDF/CSV, nuevos presets o calculadoras derivadas) manteniendo el código ligero y sin dependencias externas.

## Archivos que puedes tocar
- `static/*.js`, `datos/*.json`, `plantillas/*.html`, `build.py` y estilos mínimos estrictamente necesarios en `static/styles.css` (o `styles.css`).

## Qué NO debes tocar
- `.github/workflows/deploy.yml`, configuración del servidor ni slugs ya publicados.
- No introducir frameworks JS, bundlers (Webpack/Vite) ni librerías pesadas externas.

## Estándares técnicos
1. **JavaScript Vanilla limpio y defensivo:** validar entradas vacías, negativas, `NaN` o extremas sin romper la interfaz ni dejar `NaN €` o `Infinity` en pantalla.
2. **Precisión normativa y matemática:** respetar al céntimo las fórmulas descritas en `AGENTS.md` (AEAT, RETA, PVPC, PPM). Si cambias una fórmula, documenta la base normativa en el PR.
3. **100% cliente:** ningún dato del usuario se envía a servidores externos; usar `URLSearchParams` para compartir o `localStorage` para progreso local.
4. **Verificación obligatoria antes de entregar:** pasar `node --check` sobre todos los JS, validar todos los JSON, ejecutar `python build.py` (si aplica) y pasar `pytest` si existe `tests/`.

## Entrega
Rama `feat/<descripcion-corta>` con alcance acotado (1 Issue = 1 PR), adjuntando en el PR 3 casos de prueba con entrada y resultado esperado.
