"""Все факты резюме — в этом файле. Правьте текст здесь, затем запустите `python3 build.py`.

Сборщик сам расставляет неразрывные пробелы после коротких предлогов и перед единицами
измерения, поэтому пишите обычными пробелами.

`bullets`        — показываются и на сайте, и в PDF
`bullets_extra`  — только на сайте
`print: False`   — запись есть только на сайте
"""

SITE_URL = "https://artem-kornilov-pro.github.io"
PDF_FILE = "Artemiy_Kornilov_Resume_Data_Science.pdf"

full_name = "Артемий Корнилов"
first_name, last_name = "Артемий", "Корнилов"
initials = "АК"
title = "Data Science, Machine Learning, LLM"
target = "Отклик на Avito Data Science Bootcamp: NLP + LLM и классический ML + LLM"
hero_tagline = (
    "Студент МИЭМ НИУ ВШЭ. Строю ML- и LLM-системы целиком: данные и признаки, "
    "модели, RAG и агенты, которые сами проверяют свои ответы."
)
location = "Москва"
work_format = "удалённо или гибрид"
availability = "от 30 часов в неделю, совмещая с учёбой"

phone = "+7 930 859-87-40"
phone_public = False  # показывать телефон на публичном сайте (в PDF он есть всегда)

# Ссылки вида (адрес, подпись)
links = {
    "telegram": ("https://t.me/ArtemigKot", "@ArtemigKot"),
    "email": ("mailto:arkornil0v@yandex.ru", "arkornil0v@yandex.ru"),
    "github": ("https://github.com/Artem-Kornilov-pro", "github.com/Artem-Kornilov-pro"),
    "team": ("https://github.com/Crows-from-HSE", "github.com/Crows-from-HSE"),
}

summary = (
    "Студент НИУ ВШЭ (МИЭМ). Делаю ML- и LLM-системы от пайплайна данных и признаков "
    "до RAG-ассистентов и LLM-агентов. 2 место на Хак-контесте ФКН × Авито 2026."
)

# (заголовок, пояснение) — каждый тезис должен помещаться в одну строку PDF
summary_points = [
    ("LLM-агенты с самопроверкой", "50/50 и 25/25 контр-тестов на Хак-контесте ФКН × Авито"),
    ("Данные и признаки для ML", "Polars, Parquet, признаки без утечки будущего — проект МИЭМ × Т2"),
    ("RAG в продакшене", "ассистент на Qdrant снял нагрузку со службы поддержки"),
    ("Классический ML", "автор курса из 32 уроков: pandas, sklearn, CatBoost, PyTorch"),
    ("Занятость", availability),
]

# Подпись сайта: результат агента на Хак-контесте (две реальные точки, без промежуточных)
signature = {
    "before": 54, "after": 98,
    "before_label": "бейзлайн", "after_label": "наш агент",
    "caption": "доля верных контр-тестов на офлайн-наборах из CodeContests",
    "source": "Хак-контест ФКН × Авито, ноябрь 2026",
}

experience = [
    {
        "role": "ML-инженер, данные и признаки",
        "org": "Лаборатория МИЭМ НИУ ВШЭ × Т2",
        "period": "Ноябрь 2026 — сейчас",
        "place": "Москва",
        "tagline": (
            "«Инструмент прогнозирования перегрузки секторов сети сотовой связи». "
            "Детали проекта под NDA — открытое описание в паспорте проекта."
        ),
        "url": ("https://cabinet.miem.hse.ru/project/2808/0/passport", "Паспорт проекта"),
        "bullets": [
            "Разведочный анализ данных заказчика и постановка ML-задачи прогноза вместе "
            "с командой.",

            "Пайплайн данных на Polars: импорт выгрузок из S3, валидация, очистка "
            "и версионируемое хранилище Parquet; признаки сектора без утечки будущего.",

            "Бэкенд расчётного ядра: API на FastAPI, асинхронные batch-задачи на Celery "
            "и Redis, тесты на pytest, CI на GitLab.",
        ],
        "stack": ["Python", "Polars", "Parquet", "FastAPI", "Celery", "Redis", "S3 / MinIO",
                  "Docker", "pytest", "GitLab CI"],
    },
    {
        "role": "Автор курса «Машинное обучение для школьников»",
        "org": "Мастерсам, школа программирования",
        "period": "Октябрь — ноябрь 2026",
        "url": ("https://mastersam.org", "mastersam.org"),
        "bullets": [
            "Написал курс из 32 уроков и 4 хакатонов: от анализа данных и регрессии "
            "до kNN, случайного леса, CatBoost, кросс-валидации, SVM, кластеризации, "
            "PCA и предобработки в Pipeline.",
        ],
        "bullets_extra": [
            "Математическая база: градиентный спуск вручную на NumPy, вероятность "
            "и статистика, метрики классификации и регрессии.",

            "Блоки по PyTorch: основы нейросетей, обучение и оптимизация, свёрточные сети. "
            "Учебные соревнования с лидербордом по MAE.",
        ],
        "stack": ["pandas", "NumPy", "scikit-learn", "CatBoost", "PyTorch", "Jupyter"],
    },
    {
        "role": "Python Developer",
        "org": "Метрики Эффективности",
        "period": "Июнь — ноябрь 2025",
        "place": "Москва",
        "url": ("https://smart-kpi.ru", "smart-kpi.ru"),
        "bullets": [
            "С нуля сделал RAG-ассистента для платформы бизнес-бенчмаркинга: векторизация "
            "базы знаний, поиск в Qdrant, ответ LLM с учётом контекста.",

            "Встроили ассистента в веб-интерфейс — нагрузка на службу поддержки снизилась.",
        ],
        "stack": ["Python", "RAG", "Qdrant", "LLM"],
    },
    {
        "role": "Python-разработчик и преподаватель Python",
        "org": "фриланс и Школа Цифровых Технологий",
        "period": "Март 2024 — сейчас",
        "url": ("https://cmit.ru/kursk", "cmit.ru/kursk"),
        "note": "Сервисы на FastAPI, Telegram-боты, PostgreSQL, Redis, Docker, "
                "CI на GitHub Actions. Вёл курсы Python для школьников, включая работу с LLM.",
        "compact": True,
    },
]

team = {
    "name": "Crows from HSE",
    "full": "студенческая команда МИЭМ НИУ ВШЭ",
    "url": ("https://github.com/Crows-from-HSE", "github.com/Crows-from-HSE"),
}

featured = {
    "title": "Хак-контест ФКН × Авито",
    "result": "2 место",
    "meta": "Команда Crows from HSE, 27–29 ноября 2026",
    "role_line": "Продакт-менеджер и основной разработчик агента (88 из 96 коммитов).",
    "links": [
        ("https://github.com/Crows-from-HSE/hackcontest-agent", "Код агента"),
        ("https://cs.hse.ru/olymp/hackcontest/", "Страница контеста"),
    ],
    "tagline": (
        "LLM-агент по условию алгоритмической задачи и неверному решению находит "
        "контр-тест: вход, на котором решение ошибается, падает или не укладывается "
        "в лимит времени."
    ),
    "bullets": [
        "Модель не угадывает тесты, а пишет инструменты — валидатор, генератор "
        "и проверщик; перебор ищет тест, реальный запуск подтверждает. Ложные заявки: "
        "с 51 до 0.",

        "Журнал из 49 экспериментов на 7 офлайн-наборах из CodeContests и 4 моделях; "
        "три ступени поиска с ростом бюджета, встроенный судья с оракулами.",
    ],
    "metrics": [
        ("98%", "верных тестов при бейзлайне 54%"),
        ("50/50", "пар засчитано на онлайн-этапе"),
        ("25/25", "пар в финале, 5 из 5 задач"),
        ("116/116", "на 24 новых задачах после финала"),
    ],
}

other_hackathons = [
    {
        "title": "GreenCity",
        "event": "Лидеры цифровой трансформации 2026",
        "result": "финалисты",
        "text": "Автоматическое проектирование озеленения по DXF-плану города с учётом "
                "охранных зон коммуникаций и нормативных отступов.",
        "url": ("https://github.com/Crows-from-HSE/GreenCity", "Код проекта"),
    },
]

projects = [
    {
        "title": "Botsight",
        "text": "AI-модуль аналитики Telegram-ботов: темы через эмбеддинги и HDBSCAN, "
                "вопросы текстом → SQL к ClickHouse, аномалии.",
        "stack": "Qdrant, sklearn, ClickHouse",
        "url": "https://github.com/Artem-Kornilov-pro/Botsight",
    },
    {
        "title": "Janus Platform",
        "text": "LLM-разбор договоров: OCR, граф знаний для GraphRAG; правки юриста дают "
                "точность по типам сущностей и улучшают промпты.",
        "stack": "LLM, Neo4j, Tesseract, MCP",
        "url": "https://github.com/Artem-Kornilov-pro/janus-platform",
    },
    {
        "title": "Formatly",
        "text": "LLM размечает структуру Word-документа, оформление по ГОСТ применяют "
                "правила, результат проверяет валидатор.",
        "stack": "LLM, FastAPI, Celery",
        "url": "https://github.com/Artem-Kornilov-pro/Formatly",
    },
    {
        "title": "mcp-ai-assistant",
        "stars": 17,
        "text": "Терминальный LLM-ассистент на MCP: 134 инструмента для файлов, GitHub "
                "и Google Sheets.",
        "stack": "LLM, MCP, Python",
        "url": "https://github.com/Artem-Kornilov-pro/mcp-ai-assistant",
    },
    {
        "title": "Scrapyard",
        "stars": 71,
        "text": "Сбор данных как сервис: задания по расписанию, Playwright, агрегации "
                "в MongoDB.",
        "stack": "Playwright, Celery, MongoDB",
        "url": "https://github.com/Artem-Kornilov-pro/Scrapyard",
    },
]

education = {
    "school": "НИУ ВШЭ, МИЭМ им. А. Н. Тихонова",
    "degree": "Бакалавриат «Цифровые технологии и телекоммуникации»",
    "period": "2026 — сейчас, 1 курс",
    "url": ("https://www.hse.ru/ba/it", "hse.ru/ba/it"),
}

skills = [
    ("ML и данные", ["Python", "pandas", "NumPy", "Polars", "scikit-learn", "CatBoost",
                     "PyTorch", "SQL"]),
    ("LLM и NLP", ["RAG", "GraphRAG", "эмбеддинги", "Qdrant", "FAISS", "LLM-агенты",
                   "MCP", "LangGraph"]),
    ("Инженерия", ["FastAPI", "Docker", "Celery", "Redis", "Kafka", "ClickHouse",
                   "pytest"]),
]

languages = [("Русский", "родной"), ("Английский", "B1")]

photos = {
    "portrait": "assets/photo.jpg",
    "team": "assets/hackathon.jpg",
    "lct": "assets/lct.jpg",
    "lct_caption": "С напарником по команде на «Лидерах цифровой трансформации 2026».",
    "team_caption_short": "Награждение, 2 место. Я — четвёртый слева.",
    "team_caption": "Награждение Хак-контеста ФКН × Авито, ноябрь 2026. "
                    "Я — четвёртый слева, в коричневом пиджаке.",
}
