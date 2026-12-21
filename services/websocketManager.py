from fastapi import WebSocket, WebSocketDisconnect
import asyncio

class WebSocketManager:
    def __init__(self):
        self.connections = []
        self.lock = asyncio.Lock()

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.connections:
            self.connections.remove(websocket)
