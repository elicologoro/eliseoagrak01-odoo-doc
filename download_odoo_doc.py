#!/usr/bin/env python3
"""
Descarga la documentación dinámica de Odoo 19+ (/doc) a archivos JSON locales.

Fuentes oficiales (módulo api_doc):
  - /doc-bearer/index.json          (auth: API key)
  - /doc-bearer/<modelo>.json       (auth: API key)
  - /doc/index.json                 (auth: sesión web)
  - /doc/<modelo>.json              (auth: sesión web)

Requisitos en Odoo:
  - Usuario en el grupo "Technical Documentation Users" (api_doc.group_allow_doc)
  - API key generada en Preferencias → Seguridad de la cuenta

Uso:
  export ODOO_URL="https://eliseoagrak01.odoo.com"
  export ODOO_API_KEY="tu_api_key"
  python download_odoo_doc.py

  # o con usuario/contraseña:
  export ODOO_LOGIN="usuario@empresa.com"
  export ODOO_PASSWORD="tu_password"
  python download_odoo_doc.py --auth session
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

DEFAULT_URL = "https://eliseoagrak01.odoo.com"
DEFAULT_OUTPUT = Path(__file__).resolve().parent / "output"
CONNECT_TIMEOUT = 15
READ_TIMEOUT = 120
REQUEST_TIMEOUT = (CONNECT_TIMEOUT, READ_TIMEOUT)


@dataclass
class OdooDocClient:
    base_url: str
    session: requests.Session
    auth_mode: str  # "bearer" | "session"
    api_key: str | None = None

    @property
    def doc_prefix(self) -> str:
        return "/doc-bearer" if self.auth_mode == "bearer" else "/doc"

    def _headers(self) -> dict[str, str]:
        headers = {
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "odoo-doc-export/1.0",
            "Cache-Control": "no-cache",
        }
        if self.auth_mode == "bearer" and self.api_key:
            headers["Authorization"] = f"bearer {self.api_key}"
        return headers

    def _post_json(self, path: str, payload: dict | None = None) -> Any:
        url = f"{self.base_url.rstrip('/')}{path}"
        response = self.session.post(
            url,
            headers=self._headers(),
            json=payload or {},
            timeout=REQUEST_TIMEOUT,
        )
        if response.status_code == 304:
            return None
        if not response.ok:
            self._raise_api_error(response)
        if not response.content:
            return None
        return response.json()

    @staticmethod
    def _raise_api_error(response: requests.Response) -> None:
        try:
            body = response.json()
            message = body.get("message") or body.get("name") or response.text
        except ValueError:
            message = response.text[:500]
        raise RuntimeError(f"HTTP {response.status_code} en {response.url}: {message}")

    def fetch_index(self) -> dict[str, Any]:
        data = self._post_json(f"{self.doc_prefix}/index.json")
        if not isinstance(data, dict) or "models" not in data:
            raise RuntimeError(
                "Respuesta inesperada de index.json. "
                "Verifica permisos (grupo Technical Documentation Users) y autenticación."
            )
        return data

    def fetch_model(self, model_name: str) -> dict[str, Any]:
        safe_name = model_name.replace("/", "_")
        data = self._post_json(f"{self.doc_prefix}/{safe_name}.json")
        if data is None:
            raise RuntimeError(f"Sin contenido para el modelo {model_name}")
        return data


def login_session(base_url: str, login: str, password: str) -> requests.Session:
    session = requests.Session()
    login_url = f"{base_url.rstrip('/')}/web/login"
    response = session.get(login_url, params={"redirect": "/doc"}, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()

    csrf_match = re.search(r'name="csrf_token"\s+value="([^"]+)"', response.text)
    if not csrf_match:
        csrf_match = re.search(r'csrf_token:\s*"([^"]+)"', response.text)
    if not csrf_match:
        raise RuntimeError("No se pudo obtener csrf_token de la página de login.")

    csrf_token = csrf_match.group(1)
    post = session.post(
        login_url,
        data={
            "login": login,
            "password": password,
            "csrf_token": csrf_token,
            "redirect": "/doc",
        },
        timeout=REQUEST_TIMEOUT,
        allow_redirects=True,
    )
    post.raise_for_status()

    if "login" in post.url and "error" in post.text.lower():
        raise RuntimeError("Login fallido. Revisa usuario y contraseña.")

    # Comprobar acceso a /doc
    doc_page = session.get(f"{base_url.rstrip('/')}/doc", timeout=REQUEST_TIMEOUT)
    if doc_page.status_code == 403 or "login" in doc_page.url:
        raise RuntimeError(
            "Sesión creada pero sin acceso a /doc. "
            "El usuario debe pertenecer al grupo 'Technical Documentation Users'."
        )
    return session


def build_client(args: argparse.Namespace) -> OdooDocClient:
    base_url = (args.url or os.getenv("ODOO_URL") or DEFAULT_URL).rstrip("/")
    api_key = args.api_key or os.getenv("ODOO_API_KEY")
    login = args.login or os.getenv("ODOO_LOGIN")
    password = args.password or os.getenv("ODOO_PASSWORD")

    auth_mode = args.auth
    if auth_mode == "auto":
        auth_mode = "bearer" if api_key else "session"

    if auth_mode == "bearer":
        if not api_key:
            raise SystemExit(
                "Falta API key. Genera una en Odoo (Preferencias → Seguridad → Nueva API Key) "
                "y define ODOO_API_KEY o usa --api-key."
            )
        return OdooDocClient(
            base_url=base_url,
            session=requests.Session(),
            auth_mode="bearer",
            api_key=api_key,
        )

    if not login or not password:
        raise SystemExit(
            "Falta login/contraseña. Define ODOO_LOGIN y ODOO_PASSWORD o usa --login/--password."
        )
    session = login_session(base_url, login, password)
    return OdooDocClient(
        base_url=base_url,
        session=session,
        auth_mode="session",
    )


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)


def write_summary(output_dir: Path, meta: dict[str, Any], index: dict[str, Any]) -> None:
    models = index.get("models", [])
    modules = index.get("modules", [])
    lines = [
        "# Documentación dinámica Odoo",
        "",
        f"- **Instancia:** {meta['url']}",
        f"- **Descargado:** {meta['downloaded_at']}",
        f"- **Auth:** {meta['auth_mode']}",
        f"- **Módulos instalados:** {len(modules)}",
        f"- **Modelos documentados:** {len(models)}",
        "",
        "## Estructura",
        "",
        "- `index.json` — índice global (módulos, modelos, campos, métodos)",
        "- `models/<modelo>.json` — detalle por modelo (fields_get, firmas, docstrings)",
        "- `modules.json` — lista de módulos instalados",
        "",
        "## Consumir la API JSON-2",
        "",
        "Documentación oficial: https://www.odoo.com/documentation/19.0/developer/reference/external_api.html",
        "",
        "```http",
        f"POST {meta['url']}/json/2/res.partner/search_read",
        "Authorization: bearer <API_KEY>",
        "Content-Type: application/json",
        "",
        '{"domain": [], "fields": ["name"], "limit": 10}',
        "```",
        "",
        "## Modelos (índice)",
        "",
        "| Modelo | Nombre | Métodos | Campos |",
        "|--------|--------|---------|--------|",
    ]
    for item in sorted(models, key=lambda m: m.get("model", "")):
        model = item.get("model", "")
        name = (item.get("name") or "").replace("|", "\\|")
        methods = len(item.get("methods") or [])
        fields = len(item.get("fields") or {})
        lines.append(f"| `{model}` | {name} | {methods} | {fields} |")

    (output_dir / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def download_model(
    client: OdooDocClient,
    model_name: str,
    models_dir: Path,
    retries: int,
) -> tuple[str, str | None]:
    out_path = models_dir / f"{model_name}.json"
    if out_path.exists():
        return model_name, "skipped"

    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            data = client.fetch_model(model_name)
            save_json(out_path, data)
            return model_name, "ok"
        except Exception as exc:  # noqa: BLE001
            last_error = exc
            if attempt < retries:
                time.sleep(min(2 ** attempt, 10))
    return model_name, f"error: {last_error}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Descarga /doc de una instancia Odoo 19+")
    parser.add_argument("--url", help=f"URL base (default: {DEFAULT_URL})")
    parser.add_argument("--api-key", dest="api_key", help="API key Odoo (recomendado)")
    parser.add_argument("--login", help="Email de login Odoo")
    parser.add_argument("--password", help="Contraseña Odoo")
    parser.add_argument(
        "--auth",
        choices=["auto", "bearer", "session"],
        default="auto",
        help="Modo de autenticación (default: auto)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Carpeta de salida (default: {DEFAULT_OUTPUT})",
    )
    parser.add_argument(
        "--models",
        nargs="*",
        help="Solo descargar estos modelos (ej: res.partner sale.order)",
    )
    parser.add_argument("--workers", type=int, default=4, help="Descargas paralelas de modelos")
    parser.add_argument("--retries", type=int, default=3, help="Reintentos por modelo")
    parser.add_argument("--limit", type=int, default=0, help="Máximo de modelos (0 = todos)")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output_dir = args.output.resolve()
    models_dir = output_dir / "models"
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Conectando a {args.url or os.getenv('ODOO_URL') or DEFAULT_URL} ...")
    client = build_client(args)

    print("Descargando índice /doc ...")
    index = client.fetch_index()
    save_json(output_dir / "index.json", index)
    save_json(output_dir / "modules.json", {"modules": index.get("modules", [])})

    all_models = [m["model"] for m in index.get("models", []) if m.get("model")]
    if args.models:
        wanted = set(args.models)
        all_models = [m for m in all_models if m in wanted]
        missing = wanted - set(all_models)
        if missing:
            print(f"⚠️  Modelos no encontrados en el índice: {', '.join(sorted(missing))}")

    if args.limit and args.limit > 0:
        all_models = all_models[: args.limit]

    meta = {
        "url": client.base_url,
        "auth_mode": client.auth_mode,
        "downloaded_at": datetime.now(timezone.utc).isoformat(),
        "odoo_version_endpoint": f"{client.base_url}/web/version",
        "doc_endpoints": {
            "index": f"{client.base_url}{client.doc_prefix}/index.json",
            "model": f"{client.base_url}{client.doc_prefix}/<modelo>.json",
            "json2_api": f"{client.base_url}/json/2/<modelo>/<metodo>",
        },
        "model_count": len(all_models),
    }
    save_json(output_dir / "meta.json", meta)

    total = len(all_models)
    print(f"Descargando {total} modelos en {models_dir} ...")

    ok = skipped = failed = 0
    workers = max(1, args.workers)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {
            pool.submit(download_model, client, model_name, models_dir, args.retries): model_name
            for model_name in all_models
        }
        for i, future in enumerate(as_completed(futures), start=1):
            model_name, status = future.result()
            if status == "ok":
                ok += 1
                mark = "✓"
            elif status == "skipped":
                skipped += 1
                mark = "·"
            else:
                failed += 1
                mark = "✗"
                print(f"  {mark} {model_name}: {status}", file=sys.stderr)
            if i % 25 == 0 or i == total:
                print(f"  Progreso: {i}/{total} (ok={ok}, omitidos={skipped}, errores={failed})")

    write_summary(output_dir, meta, index)

    print()
    print(f"Listo. Archivos en: {output_dir}")
    print(f"  index.json      — {len(index.get('models', []))} modelos en índice")
    print(f"  models/         — {ok} descargados, {skipped} omitidos, {failed} errores")
    print(f"  README.md       — resumen para el repositorio")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
