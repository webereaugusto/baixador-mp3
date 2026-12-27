#!/bin/zsh
# Baixador de vídeos do YouTube — macOS
# Dê dois cliques neste arquivo. Na primeira vez, ele instala o que falta.

cd "$(dirname "$0")"

if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 não encontrado. Instale em https://www.python.org/downloads/macos/ e tente de novo."
  read -k 1 "?Pressione qualquer tecla para fechar..."
  exit 1
fi

if ! python3 -c "import yt_dlp" >/dev/null 2>&1; then
  echo "Instalando o yt-dlp (só na primeira vez)..."
  python3 -m pip install --user -U "yt-dlp[default]"
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo ""
  echo "Aviso: ffmpeg não encontrado. Sem ele, o MP3 e a junção de vídeo+áudio"
  echo "em alta qualidade podem falhar. Para instalar: brew install ffmpeg"
  echo "(Homebrew: https://brew.sh)"
  echo ""
fi

echo ""
echo "=== Baixador de vídeos do YouTube ==="
read "URL?Cole a URL do vídeo: "
echo "Formato: [1] Vídeo MP4   [2] Só o áudio MP3"
read "FMT?Escolha (1 ou 2): "

if [ "$FMT" = "2" ]; then
  python3 baixar_video.py "$URL" --audio
else
  python3 baixar_video.py "$URL"
fi

echo ""
read -k 1 "?Pronto. Pressione qualquer tecla para fechar..."
