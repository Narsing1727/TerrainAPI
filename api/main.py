from fastapi import FastAPI
from api.routes import terrain, jobs, health
from db.session import init_db

app = FastAPI(
    title="Nerolith Terrain API",
    version="1.0.0"
)

app.include_router(health.router)
app.include_router(terrain.router, prefix="/terrain/v1")
app.include_router(jobs.router, prefix="/terrain/v1")


@app.on_event("startup")
async def startup():
    await init_db()