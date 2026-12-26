#!/usr/bin/env python3
"""
Baixador de vídeos do YouTube.

Uso:
    python baixar_video.py                     # pede a URL na tela
    python baixar_video.py <URL>               # baixa direto
    python baixar_video.py <URL> --audio       # baixa só o áudio (MP3)
    python baixar_video.py <URL> --qualidade 720

Requer: yt-dlp (pip install yt-dlp) e ffmpeg no PATH para juntar
vídeo+áudio em alta qualidade e para converter o áudio em MP3.
"""

import argparse
import sys
from pathlib import Path

try:
    from yt_dlp import YoutubeDL
except ImportError:
    sys.exit("Falta o yt-dlp. Instale com:  pip install yt-dlp")


def baixar(url: str, audio: bool = False, qualidade: int | None = None,
           pasta: str = "downloads") -> None:
    destino = Path(pasta)
    destino.mkdir(parents=True, exist_ok=True)

    if audio:
        formato = "bestaudio/best"
        pos = [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }]
    elif qualidade:
        formato = (
            f"bestvideo[height<={qualidade}][ext=mp4]+bestaudio[ext=m4a]/"
            f"best[height<={qualidade}]/best"
        )
        pos = []
    else:
        formato = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best"
        pos = []

    opcoes = {
        "format": formato,
        "outtmpl": str(destino / "%(title)s.%(ext)s"),
        "merge_output_format": "mp4",
        "postprocessors": pos,
        "noplaylist": True,
    }

    with YoutubeDL(opcoes) as ydl:
        info = ydl.extract_info(url, download=True)
        print(f"\nPronto: {info.get('title', url)}")
        print(f"Salvo em: {destino.resolve()}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Baixa um vídeo do YouTube a partir da URL.")
    parser.add_argument("url", nargs="?", help="URL do vídeo (se omitir, o programa pergunta)")
    parser.add_argument("--audio", action="store_true", help="baixar só o áudio em MP3")
    parser.add_argument("--qualidade", type=int, choices=[360, 480, 720, 1080, 1440, 2160],
                        help="altura máxima do vídeo (ex.: 720)")
    parser.add_argument("--pasta", default="downloads", help="pasta de destino (padrão: downloads)")
    args = parser.parse_args()

    url = args.url or input("Cole a URL do vídeo do YouTube: ").strip()
    if not url:
        sys.exit("Nenhuma URL informada.")

    baixar(url, audio=args.audio, qualidade=args.qualidade, pasta=args.pasta)


if __name__ == "__main__":
    main()
