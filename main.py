from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
import json

from routers.matches import router as router_matches

app = FastAPI()
app.include_router(router_matches)

templates = Jinja2Templates(directory='templates')

@app.get("/{full_path:path}", response_class=HTMLResponse)
async def catch_all(request: Request, full_path: str):
    return templates.TemplateResponse(request=request, name='match.html')

