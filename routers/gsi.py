from fastapi import APIRouter, Request
from services.gameState import game_state

router = APIRouter()




@router.post('/gsi')
async def receive_gsi(request: Request):
    gsi_data = await request.json()
    if gsi_data.get('player'):
        message = game_state.convertRawGsi(gsi_data)
