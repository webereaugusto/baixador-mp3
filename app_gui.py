#!/usr/bin/env python3
"""Baixador de vídeos do YouTube — janela simples (Tkinter)."""
import threading
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

from yt_dlp import YoutubeDL


def baixar(url, audio, qualidade, log):
    pasta = Path.home() / "Downloads" / "baixador-mp3"
    pasta.mkdir(parents=True, exist_ok=True)
    if audio:
        formato = "bestaudio/best"
        pos = [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3",
                "preferredquality": "192"}]
    elif qualidade:
        formato = (f"bestvideo[height<={qualidade}][ext=mp4]+bestaudio[ext=m4a]/"
                   f"best[height<={qualidade}]/best")
        pos = []
    else:
        formato = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best"
        pos = []

    def progresso(d):
        if d["status"] == "downloading":
            log(f"Baixando... {d.get('_percent_str', '').strip()}")
        elif d["status"] == "finished":
            log("Download concluído, convertendo...")

    opcoes = {
        "format": formato,
        "outtmpl": str(pasta / "%(title)s.%(ext)s"),
        "merge_output_format": "mp4",
        "postprocessors": pos,
        "noplaylist": True,
        "progress_hooks": [progresso],
        "quiet": True,
        "no_warnings": True,
    }
    with YoutubeDL(opcoes) as ydl:
        info = ydl.extract_info(url, download=True)
    return info.get("title", url), pasta


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Baixador de vídeos do YouTube")
        self.geometry("560x300")
        self.resizable(False, False)

        ttk.Label(self, text="URL do vídeo:").pack(anchor="w", padx=16, pady=(16, 4))
        self.url = ttk.Entry(self, width=70)
        self.url.pack(padx=16, fill="x")
        self.url.focus()

        linha = ttk.Frame(self)
        linha.pack(padx=16, pady=12, fill="x")
        ttk.Label(linha, text="Formato:").pack(side="left")
        self.formato = ttk.Combobox(linha, values=["Vídeo (MP4)", "Só o áudio (MP3)"],
                                    state="readonly", width=18)
        self.formato.current(0)
        self.formato.pack(side="left", padx=(6, 20))
        ttk.Label(linha, text="Qualidade:").pack(side="left")
        self.qualidade = ttk.Combobox(
            linha, values=["Melhor", "1080p", "720p", "480p", "360p"],
            state="readonly", width=10)
        self.qualidade.current(2)
        self.qualidade.pack(side="left", padx=6)

        self.botao = ttk.Button(self, text="Baixar", command=self.iniciar)
        self.botao.pack(padx=16, pady=8, fill="x", ipady=6)

        self.status = ttk.Label(self, text="Cole a URL e clique em Baixar.",
                                wraplength=528)
        self.status.pack(padx=16, pady=8, anchor="w")

    def log(self, texto):
        self.after(0, lambda: self.status.config(text=texto))

    def iniciar(self):
        url = self.url.get().strip()
        if not url:
            messagebox.showwarning("Falta a URL", "Cole a URL do vídeo primeiro.")
            return
        audio = self.formato.current() == 1
        q = self.qualidade.get()
        qualidade = None if q == "Melhor" else int(q.rstrip("p"))
        self.botao.config(state="disabled")
        self.log("Começando...")

        def trabalho():
            try:
                titulo, pasta = baixar(url, audio, qualidade, self.log)
                self.log(f"Pronto: {titulo}\nSalvo em {pasta}")
            except Exception as e:
                self.log(f"Falhou: {e}")
            finally:
                self.after(0, lambda: self.botao.config(state="normal"))

        threading.Thread(target=trabalho, daemon=True).start()


if __name__ == "__main__":
    App().mainloop()
