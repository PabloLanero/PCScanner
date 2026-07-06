from fastapi import WebSocket, APIRouter
from services.memory import RAM 
import json
import asyncio
router = APIRouter()

@router.websocket("/ram")
async def memory(websocket: WebSocket):
    """
    Conseguiremos aqui todos los datos de la ram
    """
    await websocket.accept()
    resp = RAM()
    
    while True:
        content = resp.getData()
        await websocket.send_json(content)
        await asyncio.sleep(3)