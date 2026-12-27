#!/usr/bin/env python3
"""
Servidor de download do baixador-mp3.

Recebe POST /baixar com JSON {"url", "formato", "qualidade"} e devolve
o arquivo (vídeo MP4 ou áudio MP3). A página no GitHub Pages chama aqui.

Uso local:
    pip install fastapi uvicorn yt-dlp
    uvicorn servidor:app --host 0.0.0.0 --port 8000

No Render, o start command é:
    uvicorn servidor:app --host 0.0.0.0 --port $PORT
"""

import os
import re
import tempfile
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from yt_dlp import YoutubeDL

app = FastAPI(title="baixador-mp3")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://webereaugusto.github.io",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
    ],
    allow_methods=["POST", "GET"],
    allow_headers=["Content-Type"],
    expose_headers=["Content-Disposition"],
)


class Pedido(BaseModel):
    url: str
    formato: str = "video"          # "video" ou "audio"
    qualidade: str | None = None    # altura máxima, ex.: "720"


@app.get("/")
def saude():
    return {"ok": True, "servico": "baixador-mp3"}


@app.post("/baixar")
def baixar(pedido: Pedido):
    if not re.search(r"(youtube\.com|youtu\.be)/", pedido.url):
        raise HTTPException(400, "URL não parece ser do YouTube.")

    pasta = Path(tempfile.mkdtemp(prefix="baixador-"))

    if pedido.formato == "audio":
        formato = "bestaudio/best"
        pos = [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }]
    elif pedido.qualidade:
        q = pedido.qualidade
        formato = f"bestvideo[height<={q}][ext=mp4]+bestaudio[ext=m4a]/best[height<={q}]/best"
        pos = []
    else:
        formato = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best"
        pos = []

    opcoes = {
        "format": formato,
        "outtmpl": str(pasta / "%(title)s.%(ext)s"),
        "merge_output_format": "mp4",
        "postprocessors": pos,
        "noplaylist": True,
        "quiet": True,
        "extractor_args": {"youtube": {"player_client": ["mweb", "tv"]}},
    }

    cookies = os.environ.get("YT_COOKIES", "").strip()
    if cookies:
        arq = pasta / "cookies.txt"
        arq.write_text(cookies)
        opcoes["cookiefile"] = str(arq)

    try:
        with YoutubeDL(opcoes) as ydl:
            ydl.extract_info(pedido.url, download=True)
    except Exception as e:
        raise HTTPException(502, f"Não consegui baixar: {e}")

    arquivos = [p for p in pasta.iterdir() if p.is_file()]
    if not arquivos:
        raise HTTPException(502, "Download não gerou arquivo.")
    arquivo = max(arquivos, key=lambda p: p.stat().st_size)

    return FileResponse(
        arquivo,
        filename=arquivo.name,
        media_type="audio/mpeg" if arquivo.suffix == ".mp3" else "video/mp4",
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
