from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.templating import Jinja2Templates
import json

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# -----------------------------
# In-memory storage
# -----------------------------
clients = {}          # user_id -> WebSocket
client_names = {}     # user_id -> name
server_connections = set()   # server dashboard sockets


# -----------------------------
# HTTP ROUTES
# -----------------------------
@app.get("/")
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@app.get("/chat/{user_id}/{name}")
async def client_chat(request: Request, user_id: str, name: str):
    return templates.TemplateResponse(
        "client_chat.html",
        {"request": request, "user_id": user_id, "name": name}
    )


@app.get("/server")
async def server_page(request: Request):
    return templates.TemplateResponse("server.html", {"request": request})


# -----------------------------
# CLIENT WEBSOCKET
# -----------------------------
@app.websocket("/ws/client")
async def client_ws(ws: WebSocket):
    await ws.accept()

    try:
        # ---- receive login data ----
        login_data = json.loads(await ws.receive_text())
        user_id = login_data["id"]
        name = login_data["name"]

        clients[user_id] = ws
        client_names[user_id] = name

        # notify all server dashboards
        await notify_server({
            "type": "login",
            "id": user_id,
            "name": name
        })

        # ---- receive client messages ----
        while True:
            msg = json.loads(await ws.receive_text())

            await notify_server({
                "type": "message",
                "id": user_id,
                "name": name,
                "message": msg["message"]
            })

    except WebSocketDisconnect:
        clients.pop(user_id, None)
        client_names.pop(user_id, None)

        await notify_server({
            "type": "logout",
            "id": user_id,
            "name": name
        })


# -----------------------------
# SERVER WEBSOCKET
# -----------------------------
@app.websocket("/ws/server")
async def server_ws(ws: WebSocket):
    await ws.accept()
    server_connections.add(ws)

    # 🔹 SEND ALREADY CONNECTED CLIENTS
    for user_id, name in client_names.items():
        await ws.send_text(json.dumps({
            "type": "login",
            "id": user_id,
            "name": name
        }))

    try:
        while True:
            data = json.loads(await ws.receive_text())
            target_id = data["to"]
            message = data["message"]

            if target_id in clients:
                await clients[target_id].send_text(
                    f"SERVER: {message}"
                )

    except WebSocketDisconnect:
        server_connections.remove(ws)


# -----------------------------
# HELPER FUNCTION
# -----------------------------
async def notify_server(data: dict):
    for ws in list(server_connections):
        await ws.send_text(json.dumps(data))
