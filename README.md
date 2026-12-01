# Артемий Корнилов — резюме

Сайт-резюме и PDF под Avito Data Science Bootcamp: **https://artem-kornilov-pro.github.io**

| Файл | Что это |
|---|---|
| `content.py` | все факты резюме (текст, ссылки, даты) — править только его |
| `build.py` | собирает `index.html` (сайт) и `resume.html` (print-версия) |
| `make_pdf.sh` | пересобирает и печатает PDF через headless Chromium |
| `Artemiy_Kornilov_Resume_Data_Science.pdf` | готовый PDF на две страницы A4 |
| `assets/` | стили, шрифты Onest и Unbounded (SIL OFL), фото, иконка |

## Как обновить

```bash
python3 build.py      # пересобрать сайт
./make_pdf.sh         # пересобрать сайт и PDF (нужен Google Chrome / Chromium)
git add -A && git commit -m "resume: обновление" && git push
```

## Фото

- `assets/photo.jpg` — портрет (шапка сайта и PDF);
- `assets/hackathon.jpg` — награждение Хак-контеста (конец сайта), `assets/hackathon-print.jpg` — та же фотография для PDF;
- `assets/lct.jpg` — «Лидеры цифровой трансформации» (блок GreenCity на сайте).

Подписи к фото — в `content.py`, словарь `photos`.

## Телефон на сайте

По умолчанию телефон есть только в PDF. Чтобы показать его и на сайте, поставьте
`phone_public = True` в `content.py` и пересоберите.
