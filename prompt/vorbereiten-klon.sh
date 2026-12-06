#!/bin/bash
# Nachtlauf-Vorbereitung: Werkzeuge + saubere Klone je Blatt. Aufruf: bash vorbereiten.sh <id> [<id> ...]
set -e
if ! which pdflatex xelatex qpdf >/dev/null 2>&1; then
  apt-get update -qq >/dev/null 2>&1
  DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends texlive-latex-extra texlive-xetex \
    texlive-pictures texlive-lang-german texlive-fonts-recommended qpdf lmodern >/tmp/apt.log 2>&1
fi
python3 -c "import sympy,cv2,numpy,PIL" 2>/dev/null || pip install -q sympy opencv-python-headless numpy Pillow 2>/dev/null
for id in "$@"; do
  d=/tmp/bau/$id; rm -rf $d; mkdir -p $d
  git clone -q --depth 1 https://github.com/hz-0801/blattbau $d/blattbau
  cd $d/blattbau
  # Unabhängigkeit: keine alten Blätter, keine Läufe, kein gelobt/, kein git (kein Pull/Push zwischen Läufen)
  find r/t -type f -delete; rm -f prompt/probebestellungen.md prompt/bewertung-g.md; rm -rf prompt/laeufe prompt/gelobt archiv regal .git
  cd - >/dev/null
done
echo ok
