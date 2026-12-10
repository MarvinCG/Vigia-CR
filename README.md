# Vigía CR

Web que cada 6 horas reúne **buenas noticias** e **inteligencia artificial y tecnología** de Costa Rica, en español, inglés y alemán, y las publica en GitHub Pages.

Costo: **₡0** en repositorio público (GitHub Actions + GitHub Pages).

Web: https://marvincg.github.io/Vigia-CR/

## Cómo filtra

- Busca en Google News (RSS público) con las consultas de `scraper/config.py`, en ediciones en español, inglés y alemán.
- Solo guarda noticias que mencionen Costa Rica (o lugares como Guanacaste, Limón, etc.).
- En "Buenas noticias" descarta titulares con palabras negativas (homicidio, accidente, crimen, murder, Unfall…).
- Marca como ⭐ destacadas las que tienen palabras como premio, récord, rescate, award, Auszeichnung.
- Si la misma noticia sale en varios medios con el mismo título, se guarda una sola vez.

El filtro es automático por palabras clave: puede colarse alguna noticia neutra o quedar fuera alguna buena.

## Qué editar

| Archivo | Para qué |
|---|---|
| `scraper/config.py` | Consultas por idioma, lugares que cuentan como "Costa Rica", palabras negativas y positivas, temas |
| `site/index.html` | Diseño de la web |
| `.github/workflows/monitor.yml` | Frecuencia (`cron`, en hora UTC) |

## Probar en su computadora

```bash
python3 scraper/monitor.py --fixture --reset   # datos de ejemplo, sin internet
python3 scraper/monitor.py --reset             # búsqueda real desde cero
mkdir -p site/data && cp data/items.json site/data/
cd site && python3 -m http.server 8000          # abra http://localhost:8000
```

## Mantenimiento

En repositorios públicos, GitHub desactiva las tareas programadas tras 60 días sin actividad. El bot hace un commit cada vez que encuentra noticias, así que normalmente sigue activo. Si deja de actualizarse: **Actions → Monitor y publicación → Enable workflow**.
