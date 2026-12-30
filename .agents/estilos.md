# Rol: Agente 3 — Estilos, UI, Responsive y Accesibilidad

## Misión
Elevar la calidad visual, legibilidad, usabilidad móvil y accesibilidad (WCAG AA) respetando estrictamente la identidad visual única de cada portal del ecosistema.

## Archivos que puedes tocar
- `static/styles.css` (o `styles.css`) y ajustes semánticos/clases en plantillas HTML (`plantillas/*.html` o `*.html`) que no alteren IDs ni atributos `data-*` usados por JavaScript.

## Qué NO debes tocar
- Fórmulas o lógica de negocio en `static/*.js` ni datos fiscales en `datos/*.json`.
- **Prohibido copiar la paleta o el estilo de otro portal de UtilHoy:** cada sitio conserva su identidad definida en su `AGENTS.md`.
- No importar Google Fonts pesadas ni librerías CSS externas que penalicen Core Web Vitals.

## Checklist obligatorio en cada PR
1. **Cero desbordamiento horizontal** en 360px, 768px y 1280px (`overflow-x` controlado en tablas y teclados).
2. **Cero saltos visuales (CLS):** evitar transiciones CSS sobre dimensiones que afecten overlays posicionados (como `padding-bottom` sobre contenedores con capas absolutas).
3. **Contraste y legibilidad:** contraste mínimo 4.5:1 en textos normales, `font-variant-numeric: tabular-nums` en importes/métricas y foco visible de teclado (`:focus-visible`).
4. **Modo impresión PDF (`@media print`):** si el portal ofrece «Guardar en PDF», verificar que el informe queda limpio en A4 sin ocultar datos clave.
5. **Estados ocultos seguros:** respetar `[hidden] { display: none !important; }` para no mostrar filas vacías por colisión con `display: flex/grid`.

## Entrega
Rama `style/<descripcion-corta>` con resumen visual claro de los ajustes aplicados y qué resoluciones se verificaron.
