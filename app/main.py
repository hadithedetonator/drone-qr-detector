from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.api.stream import router

app = FastAPI(title="Drone QR Detection")

app.include_router(router)


@app.get("/")
def root():
    return FileResponse("web/index.html")