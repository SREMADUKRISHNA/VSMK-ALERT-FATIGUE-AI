from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from api.routes import router
from api.db import init_db
import yaml
import os

def load_config():
    with open("config/settings.yaml", "r") as f:
        return yaml.safe_load(f)

config = load_config()

# Initialize Database
init_db()

app = FastAPI(
    title=config['app']['name'],
    version=config['app']['version'],
    description="AI System for detecting SOC Analyst Cognitive Fatigue"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

templates = Jinja2Templates(directory="dashboard/templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=config['api']['host'], port=config['api']['port'])
