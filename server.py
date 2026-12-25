from fastapi import FastAPI, WebSocket, Request, Form, HTTPException
import uvicorn
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import sqlite3
import qrcode
import socket
import pyperclip
import os
from pathlib import Path

app = FastAPI()
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "TapTrench.db"
STATIC_DIR = BASE_DIR / "static"
STATIC_DIR.mkdir(parents=True, exist_ok=True)

MAX_TEXT_LENGTH = 10_000
MAX_HISTORY_ITEMS = 50


def get_db_connection():
    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    with get_db_connection() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS links (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )"""
        )


initialize_database()
clients: list[WebSocket] = []
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


def get_history_rows(limit=MAX_HISTORY_ITEMS):
    with get_db_connection() as conn:
        return conn.execute(
            "SELECT id, text, timestamp FROM links "
            "ORDER BY timestamp DESC, id DESC LIMIT ?",
            (limit,),
        ).fetchall()


def get_local_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("8.8.8.8", 80))
            return sock.getsockname()[0]
    except OSError:
        try:
            return socket.gethostbyname(socket.gethostname())
        except OSError:
            return "127.0.0.1"

@app.get("/")
def laptop_ui(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="laptop.html",
        context={"history": get_history_rows()},
    )

@app.get("/history")
def get_history():
    return [
        {"id": item_id, "text": text, "timestamp": timestamp}
        for item_id, text, timestamp in get_history_rows()
    ]

@app.post("/send")
async def send_link(text: str = Form(...)):
    text = text.strip()
    if not text:
        raise HTTPException(status_code=422, detail="Text cannot be empty")
    if len(text) > MAX_TEXT_LENGTH:
        raise HTTPException(
            status_code=422,
            detail=f"Text cannot exceed {MAX_TEXT_LENGTH} characters",
        )

    with get_db_connection() as conn:
        cursor = conn.execute("INSERT INTO links (text) VALUES (?)", (text,))
        item_id = cursor.lastrowid
        conn.execute(
            """DELETE FROM links
               WHERE id NOT IN (
                   SELECT id FROM links
                   ORDER BY timestamp DESC, id DESC
                   LIMIT ?
               )""",
            (MAX_HISTORY_ITEMS,),
        )

    try:
        pyperclip.copy(text)
    except Exception as e:
        print(f"Could not copy to clipboard: {e}")

    message = f"new_item:{text}"
    disconnected = []
    for client in clients.copy():
        try:
            await client.send_text(message)
        except Exception:
            disconnected.append(client)
    for client in disconnected:
        if client in clients:
            clients.remove(client)

    return {"status": "success", "id": item_id}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.append(websocket)
    try:
        while True:
            await websocket.receive_text()
    except Exception:
        pass
    finally:
        if websocket in clients:
            clients.remove(websocket)

@app.get("/phone")
def phone_ui(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="phone.html",
        context={"history": get_history_rows()},
    )


@app.get("/qr")
def qr_ui():
    ip = get_local_ip()
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(f"http://{ip}:8765/phone")
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save(STATIC_DIR / "qr.png")
    return HTMLResponse(
        content=f"<center><h2>Scan QR Code</h2>"
        f"<img src='/static/qr.png' alt='QR code'>"
        f"<p>http://{ip}:8765/phone</p></center>"
    )


@app.get("/health")
def health():
    with get_db_connection() as conn:
        conn.execute("SELECT 1").fetchone()
    return {"status": "ok"}

def start():
    print("Starting TapTrench server...")
    uvicorn.run(app, host="0.0.0.0", port=8765)

if __name__ == "__main__":
    start()
