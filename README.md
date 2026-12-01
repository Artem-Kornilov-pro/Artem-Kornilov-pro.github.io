# Артемий Корнилов — резюме

Сайт-резюме и PDF под Avito Data Science Bootcamp: **https://artem-kornilov-pro.github.io**

| Файл | Что это |
|---|---|
| `content.py` | все факты резюме (текст, ссылки, даты) — править только его |
| `build.py` | собирает `index.html` (сайт) и `resume.html` (print-версия) |
| `make_pdf.sh` | пересобирает и печатает PDF через headless Chromium |
| `Artemiy_Kornilov_Resume_Data_Science.pdf` | готовый PDF на две страницы A4 |
| `assets/` | стили, шрифт Inter (SIL OFL), иконка |

## Как обновить

```bash
python3 build.py      # пересобрать сайт
./make_pdf.sh         # пересобрать сайт и PDF (нужен Google Chrome / Chromium)
git add -A && git commit -m "resume: обновление" && git push
```

## Как добавить фото

Просто положите файлы в `assets/` и запушьте — код править не нужно:

- `assets/photo.jpg` — портрет (шапка сайта и шапка PDF);
- `assets/hackathon.jpg` — фото команды с хакатона (карточка «Хакатоны» на сайте).

После добавления фото запустите `./make_pdf.sh`, чтобы PDF обновился.

## Телефон на сайте

По умолчанию телефон есть только в PDF. Чтобы показать его и на сайте, поставьте
`phone_public = True` в `content.py` и пересоберите.
