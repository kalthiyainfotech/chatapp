from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from connection_manager import ConnectionManager
from database import messages_collection
import json
from datetime import datetime

app = FastAPI()
manager = ConnectionManager()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.websocket("/ws/chat")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()

            # Expect JSON from frontend
            message_data = json.loads(data)

            chat_doc = {
                "username": message_data["username"],
                "message": message_data["message"],
                "timestamp": datetime.utcnow()
            }

            # ✅ Save to MongoDB
            await messages_collection.insert_one(chat_doc)

            # Broadcast to all clients
            await manager.broadcast(json.dumps(chat_doc, default=str))

    except WebSocketDisconnect:
        manager.disconnect(websocket)
