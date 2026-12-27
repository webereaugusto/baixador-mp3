# Baixador de vídeos do YouTube

Programinha simples: você cola a URL de um vídeo do YouTube e ele baixa
o vídeo para a pasta `downloads/`.

## Instalação

```bash
pip install yt-dlp
```

Para baixar em alta qualidade (juntando vídeo + áudio) e para converter
áudio em MP3, instale também o **ffmpeg** e deixe ele no PATH.

## Uso

```bash
# O programa pergunta a URL
python baixar_video.py

# Baixa direto pela URL
python baixar_video.py "https://www.youtube.com/watch?v=..."

# Só o áudio, em MP3
python baixar_video.py "https://www.youtube.com/watch?v=..." --audio

# Limitar a qualidade (altura máxima)
python baixar_video.py "https://www.youtube.com/watch?v=..." --qualidade 720

# Escolher a pasta de destino
python baixar_video.py "https://www.youtube.com/watch?v=..." --pasta videos
```

## Aviso

Baixe apenas conteúdo que você tem direito de baixar (vídeos seus,
licença livre ou uso pessoal permitido). Respeite os termos do YouTube
e os direitos autorais.

## macOS (dois cliques)

Baixe o repositório (Code → Download ZIP), descompacte e dê dois cliques
em `baixar_video.command`. Na primeira vez ele instala o yt-dlp sozinho
e pergunta a URL e o formato. Se o macOS bloquear por ser de
desenvolvedor não identificado: clique com o botão direito no arquivo →
**Abrir** → **Abrir**.

Para MP3 e alta qualidade, instale o ffmpeg: `brew install ffmpeg`
(Homebrew em https://brew.sh). Sem ele, o download básico funciona.
