from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import logging

from music_manager.services.music_manager import MusicManager
from music_manager.exceptions import (
    ProviderError,
    ResolutionError,
    DownloadError,
    BeetsImportError,
)
from fastapi import HTTPException

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI()

templates = Jinja2Templates(directory=BASE_DIR / "templates")
music = MusicManager()

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static",
)


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "stats": music.stats(),
        },
    )


@app.post("/download")
async def download(url: str = Form(...)):
    try:
        music.download(url)
    except (
        ProviderError,
        ResolutionError,
        DownloadError,
        BeetsImportError,
    ) as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception:
        logger.exception("Unexpected error while downloading music")
        raise HTTPException(status_code=500, detail="Internal server error")

    return RedirectResponse("/", status_code=303)
