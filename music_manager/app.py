from pathlib import Path

from fastapi import FastAPI, Form, HTTPException, Request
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
            "success": request.query_params.get("success") == "1",
        },
    )

@app.post("/download")
async def download(
    url: str = Form(...),
    title: str | None = Form(None),
    artist: str | None = Form(None),
    album: str | None = Form(None),
    year: str | None = Form(None),
):
    try:
        parsed_year = int(year) if year and year.strip() else None

        music.download(
            url=url,
            title=title,
            artist=artist,
            album=album,
            year=parsed_year,
        )

    except (
        ProviderError,
        ResolutionError,
        DownloadError,
        BeetsImportError,
    ) as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception:
        logger.exception("Unexpected error while downloading music")
        raise HTTPException(
            status_code=500,
            detail="Internal server error",
        )

    return RedirectResponse("/?success=1", status_code=303)

@app.get("/search")
async def search(q: str):
    if not q.strip():
        return []

    tracks = music.search(q.strip(), limit=10)

    return [
        {
            "title": track.title,
            "artists": track.artists,
            "album": track.album,
            "year": track.year,
            "artwork": track.artwork,
            "source_url": track.source_url,
        }
        for track in tracks
    ]

@app.get("/add", response_class=HTMLResponse)
async def add_page(
    request: Request,
    url: str,
    title: str,
    artist: str,
    album: str = "",
    year: str = "",
):
    return templates.TemplateResponse(
        request=request,
        name="add.html",
        context={
            "url": url,
            "title": title,
            "artist": artist,
            "album": album,
            "year": year,
        },
    )