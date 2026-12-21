from fastapi import FastAPI

from routers.gsi import router as router_gsi

app = FastAPI()
app.include_router(router_gsi)
