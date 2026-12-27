#!/bin/sh
# Sobe o servidor de PO token em segundo plano e o servidor principal.
node /opt/bgutil/server/build/main.js &
exec uvicorn servidor:app --host 0.0.0.0 --port "${PORT:-8000}"
