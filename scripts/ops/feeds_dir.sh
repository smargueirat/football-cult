#!/usr/bin/env bash
# /tmp es tmpfs (RAM) con cuota por usuario: los feeds (3,3 GB, SPORTISGOOD_FR solo
# 1,1 GB y x3 durante la descarga) daban "Disk quota exceeded" (2026-11-26..30).
# Los feeds viven en disco y /tmp/feeds es un enlace, así todo lo que usa la ruta
# vieja sigue igual. /tmp se borra al reiniciar: esto corre antes de cada uso
# (daily_scan.sh, líneas de crontab) y al arrancar (~/.config/user-tmpfiles.d).
set -eu
D=/home/piojo/fc-data/feeds
mkdir -p "$D"
if [ -d /tmp/feeds ] && [ ! -L /tmp/feeds ]; then
  mv -f /tmp/feeds/* "$D"/ 2>/dev/null || true
  rm -rf /tmp/feeds
fi
[ -L /tmp/feeds ] || ln -s "$D" /tmp/feeds
