# AGENTS.md — UtilHoy Hub Raíz (`https://utilhoy.com.es/`)

## Propósito y público
Portada central y páginas legales del ecosistema **UtilHoy** en España (`es-ES`). Conecta los 4 portales satélite (`laboral`, `autonomos`, `luz`, `mecanografia`) en una cuadrícula 2×2.

## Stack y estructura
- HTML5 + CSS3 estático puro (sin build step ni JavaScript obligatorio).
- Archivos: `index.html`, `styles.css`, `robots.txt`, `sitemap.xml`, `sitemap-index.xml`, `aviso-legal/index.html`, `privacidad/index.html`, `cookies/index.html`.
- Despliegue: GitHub Actions (`.github/workflows/deploy.yml`) en `push` a `main` -> `/var/www/utilhoy.com.es/`.

## Identidad visual (intocable)
- Neo-brutalismo editorial suave: fondo crema `#FFFDF7`, bordes sólidos `#18181B`, sombras desplazadas nítidas y 4 temas de color (`Azul` Laboral, `Menta` Autónomos, `Amarillo` LuzHoy, `Violeta` MecaHoy).
- Mantener la cuadrícula simétrica 2×2 en escritorio y 1 columna limpia en móvil.

## Reglas SEO y restricciones
- Mantener sincronizado el JSON-LD (`WebSite` + `ItemList`) con los 4 portales activos.
- `sitemap.xml` solo lista URLs de `utilhoy.com.es`; `sitemap-index.xml` apunta a los 5 sitemaps del ecosistema y se declara en `robots.txt`.
- No tocar textos legales salvo correcciones de coherencia o enlaces de navegación.

## Roles disponibles
Consulta `.agents/seo.md`, `.agents/desarrollo.md`, `.agents/estilos.md`, `.agents/test.md` y `.agents/especialista.md` según la tarea.
