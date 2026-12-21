from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
import json

from routers.matches import router as router_matches
from routers.gsi import router as router_gsi

app = FastAPI()
app.include_router(router_matches)
app.include_router(router_gsi)

app.mount('/static', StaticFiles(directory=str(BASE_DIR / 'static')), name='static')

templates = Jinja2Templates(directory=str(BASE_DIR / 'templates'))

@app.get("/{full_path:path}", response_class=HTMLResponse)
async def catch_all(request: Request, full_path: str):
    return templates.TemplateResponse(request=request, name='match.html')

if __name__ == "__main__":
    import uvicorn
    import webbrowser
    import threading

    threading.Timer(
        2.0,
        lambda: webbrowser.open("http://127.0.0.1:8000")
    ).start()

    uvicorn.run(app, host="127.0.0.1", port=8000)
