import sqlite3
import json
import os
import httpx

DB_PATH = os.path.join(os.path.dirname(__file__), "securesys_offline.db")

def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    # Tabla caché para listas (reports, clients, employes)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS cache_items (
            recurso TEXT PRIMARY KEY,
            json_data TEXT NOT NULL
        )
    """)
    # Cola de operaciones creadas sin internet
    cur.execute("""
        CREATE TABLE IF NOT EXISTS sync_queue (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            method TEXT NOT NULL,
            endpoint TEXT NOT NULL,
            payload TEXT NOT NULL
        )
    """)
    # Sesión guardada localmente para abrir la app sin internet
    cur.execute("""
        CREATE TABLE IF NOT EXISTS session_cache (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            token TEXT NOT NULL,
            user_json TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def guardar_sesion_local(token: str, user: dict):
    conn = get_conn()
    conn.execute(
        "INSERT OR REPLACE INTO session_cache (id, token, user_json) VALUES (1, ?, ?)",
        (token, json.dumps(user)),
    )
    conn.commit()
    conn.close()

def obtener_sesion_local():
    conn = get_conn()
    row = conn.execute("SELECT token, user_json FROM session_cache WHERE id = 1").fetchone()
    conn.close()
    if row:
        return row["token"], json.loads(row["user_json"])
    return None, None

def borrar_sesion_local():
    conn = get_conn()
    conn.execute("DELETE FROM session_cache")
    conn.commit()
    conn.close()

def guardar_cache(recurso: str, items: list):
    conn = get_conn()
    conn.execute(
        "INSERT OR REPLACE INTO cache_items (recurso, json_data) VALUES (?, ?)",
        (recurso, json.dumps(items)),
    )
    conn.commit()
    conn.close()

def leer_cache(recurso: str) -> list:
    conn = get_conn()
    row = conn.execute("SELECT json_data FROM cache_items WHERE recurso = ?", (recurso,)).fetchone()
    conn.close()
    return json.loads(row["json_data"]) if row else []

def encolar_operacion(method: str, endpoint: str, payload: dict):
    conn = get_conn()
    conn.execute(
        "INSERT INTO sync_queue (method, endpoint, payload) VALUES (?, ?, ?)",
        (method, endpoint, json.dumps(payload)),
    )
    conn.commit()
    conn.close()

def contar_pendientes() -> int:
    conn = get_conn()
    row = conn.execute("SELECT COUNT(*) AS total FROM sync_queue").fetchone()
    conn.close()
    return row["total"] if row else 0

def sincronizar_pendientes(api_url: str, headers: dict) -> tuple[int, int]:
    """Envía las peticiones pendientes a la API. Devuelve (enviados, fallidos)."""
    conn = get_conn()
    filas = conn.execute("SELECT id, method, endpoint, payload FROM sync_queue ORDER BY id ASC").fetchall()
    enviados = 0
    fallidos = 0

    for fila in filas:
        try:
            url = f"{api_url}{fila['endpoint']}"
            data = json.loads(fila["payload"])
            if fila["method"] == "POST":
                r = httpx.post(url, json=data, headers=headers, timeout=8)
            elif fila["method"] == "PUT":
                r = httpx.put(url, json=data, headers=headers, timeout=8)
            elif fila["method"] == "DELETE":
                r = httpx.delete(url, headers=headers, timeout=8)
            else:
                continue

            if r.status_code in (200, 201):
                conn.execute("DELETE FROM sync_queue WHERE id = ?", (fila["id"],))
                conn.commit()
                enviados += 1
            else:
                fallidos += 1
        except Exception:
            fallidos += 1
            break  # Si sigue sin internet, detiene el ciclo y conserva la cola

    conn.close()
    return enviados, fallidos
