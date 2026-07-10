# Exportador de documentación dinámica Odoo (`/doc`)

Descarga localmente la documentación técnica de tu instancia Odoo 19+ (modelos, campos, métodos públicos y firmas) para consultarla offline o versionarla en GitHub.

## Qué descarga

| Archivo | Contenido |
|---------|-----------|
| `output/index.json` | Índice: módulos instalados + todos los modelos con campos y métodos |
| `output/models/<modelo>.json` | Detalle del modelo: `fields_get`, parámetros, docstrings HTML |
| `output/modules.json` | Lista de módulos instalados |
| `output/meta.json` | Metadatos de la exportación |
| `output/README.md` | Resumen generado automáticamente |

## Requisitos en Odoo

1. Instancia Odoo 19+ con módulo `api_doc` (incluido en saas~19).
2. Usuario en el grupo **Technical Documentation Users**.
3. **API key** (recomendado): Preferencias → Seguridad de la cuenta → Nueva API Key.

Documentación oficial:
- [External JSON-2 API](https://www.odoo.com/documentation/19.0/es/developer/reference/external_api.html)
- Interfaz web: `https://tu-instancia.odoo.com/doc`

## Uso rápido

```bash
cd odoo_doc_export
cp .env.example .env
# Edita .env y pega tu ODOO_API_KEY

# Cargar variables (opcional)
set -a && source .env && set +a

python3 download_odoo_doc.py
```

Con argumentos explícitos:

```bash
python3 download_odoo_doc.py \
  --url https://eliseoagrak01.odoo.com \
  --api-key "TU_API_KEY" \
  --output ./output
```

Solo algunos modelos:

```bash
python3 download_odoo_doc.py --models res.partner sale.order account.move
```

## Subir a GitHub

```bash
cd output
git init
git add index.json modules.json meta.json README.md models/
git commit -m "Exportar documentación dinámica Odoo"
```

> **Nota:** El índice completo puede pesar varios MB si tienes muchos módulos instalados. Puedes usar `--limit 50` para una prueba inicial.

## Endpoints usados por el script

Autenticación con API key (recomendado):

- `POST /doc-bearer/index.json`
- `POST /doc-bearer/<modelo>.json`

Autenticación con sesión web (`--auth session`):

- `POST /doc/index.json`
- `POST /doc/<modelo>.json`
