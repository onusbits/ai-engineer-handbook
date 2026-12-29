# Topic: 1.2.5 WebSockets (server)
# Setup once: uv add fastapi "uvicorn[standard]"
# Run server (terminal 1): uv run uvicorn chat_server:app --app-dir stage-01/1.2.5-websockets
# Run client (terminal 2): uv run stage-01/1.2.5-websockets/chat_client.py
# Use case: live chat. Server pushes messages without the client asking again.
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI()
connected: list[WebSocket] = []  # everyone who is online right now


@app.websocket("/ws")
async def chat(websocket: WebSocket):
    await websocket.accept()  # connection stays open after this
    connected.append(websocket)
    try:
        while True:
            text = await websocket.receive_text()
            for client in connected:  # send to everybody (broadcast)
                await client.send_text(f"Someone said: {text}")
    except WebSocketDisconnect:
        connected.remove(websocket)
