#!/usr/bin/env bash
# Пересобирает сайт и печатает resume.html в PDF через headless Chromium.
#   ./make_pdf.sh                     обычный запуск
#   CHROMIUM=/путь/к/браузеру ./make_pdf.sh
set -euo pipefail
cd "$(dirname "$0")"
PYTHON="${PYTHON:-python3}"

PDF_NAME="$($PYTHON -c 'import content; print(content.PDF_FILE)')"

find_chromium() {
  local c
  for c in \
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    "/Applications/Chromium.app/Contents/MacOS/Chromium" \
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" \
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" \
    "$HOME"/Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-mac-arm64/chrome-headless-shell \
    "$HOME"/Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-mac-x64/chrome-headless-shell \
    "$HOME"/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell \
    "$HOME"/.cache/ms-playwright/chromium_headless_shell-*/chrome-linux/headless_shell \
    ; do
    [ -x "$c" ] && { echo "$c"; return 0; }
  done
  return 1
}

[ -n "${CHROMIUM:-}" ] || CHROMIUM="$(find_chromium)" || {
  echo "Chromium не найден: установите Google Chrome или задайте CHROMIUM=/путь/к/браузеру" >&2
  exit 1
}

$PYTHON build.py

"$CHROMIUM" --headless --no-sandbox --disable-gpu --hide-scrollbars --no-pdf-header-footer \
  --user-data-dir="$(mktemp -d)" --virtual-time-budget=8000 \
  --print-to-pdf="$PDF_NAME" "file://$PWD/resume.html" 2>/dev/null

# Метаданные и проверка числа страниц: страниц должно быть столько же, сколько .sheet в resume.html.
$PYTHON - "$PDF_NAME" <<'EOF'
import re
import sys

pdf = sys.argv[1]
try:
    from pypdf import PdfReader, PdfWriter
except ImportError:
    print(f"{pdf}: pypdf не установлен, метаданные и число страниц не проверены")
    sys.exit(0)

reader = PdfReader(pdf)
expected = len(re.findall(r'class="sheet"', open("resume.html", encoding="utf-8").read()))
pages = len(reader.pages)
print(f"{pdf}: страниц {pages}, листов в resume.html {expected}")
if pages != expected:
    sys.exit(f"Ошибка: содержимое не помещается на {expected} страниц(ы) — сократите текст или отступы.")

writer = PdfWriter()
for page in reader.pages:
    writer.add_page(page)
writer.add_metadata({
    "/Title": "Артемий Корнилов — резюме, Data Science / Machine Learning / LLM",
    "/Author": "Артемий Корнилов",
    "/Subject": "Отклик на Avito Data Science Bootcamp",
    "/Keywords": "Data Science, Machine Learning, LLM, RAG, Python, PyTorch, CatBoost, НИУ ВШЭ",
    "/Creator": "Артемий Корнилов",
})
with open(pdf, "wb") as f:
    writer.write(f)
EOF
