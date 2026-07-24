from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

import subprocess
import docker

client = docker.from_env()

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):

    container = client.containers.get("beets")
    result = container.exec_run("beet stats")
    stats = result.output.decode()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "stats": stats,
        },
    )


@app.post("/download")
async def download(url: str = Form(...)):

    subprocess.run(
        [
            "music-add",
            url,
        ]
    )

    nav = client.containers.get("navidrome")
    nav.exec_run("navidrome scan")

    return RedirectResponse("/", status_code=303)
