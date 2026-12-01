#!/usr/bin/env python3
"""Собирает index.html (сайт) и resume.html (версия для печати в PDF) из content.py.

    python3 build.py     пересобрать оба файла
    ./make_pdf.sh        пересобрать и напечатать PDF
"""
import html
import re
from pathlib import Path

import content as C

ROOT = Path(__file__).resolve().parent

NB = " "
_SHORT_WORDS = r"(?:в|с|на|по|за|до|из|у|и|о|к|не|ни|ко|со|об|от|я|а)"


def typograph(text):
    """Неразрывный пробел после коротких предлогов и союзов, перед словами после чисел."""
    text = re.sub(rf"(?<![\w»)])({_SHORT_WORDS}) (?=\S)", rf"\1{NB}", text)
    text = re.sub(r"(\d) (?=\d{3}(?!\d))", rf"\1{NB}", text)
    text = re.sub(r"(\d) (?=[a-zA-Zа-яё%]{1,14}(?!\w))", rf"\1{NB}", text)
    text = text.replace(" — ", f"{NB}— ")
    return text


def T(text):
    return typograph(html.escape(text, quote=False))


def A(url, label, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<a{c} href="{html.escape(url, quote=True)}" target="_blank" '
            f'rel="noopener">{T(label)}</a>')


def ul(items, cls):
    return f'<ul class="{cls}">' + "".join(f"<li>{T(i)}</li>" for i in items) + "</ul>"


def exists(path):
    return (ROOT / path).exists()


# ── общие блоки ───────────────────────────────────────────────────────────────

def points_block():
    rows = "".join(f"<li><b>{T(h)}.</b> {T(t)}</li>" for h, t in C.summary_points)
    return f'<ul class="points">{rows}</ul>'


def entry(e, print_mode=False):
    cls = "job" + (" job--compact" if e.get("compact") else "")
    link = f'<p class="job-link">{A(*e["url"])}</p>' if e.get("url") else ""
    place = f'<span class="job-place">{T(e["place"])}</span>' if e.get("place") else ""
    body = [f'<h3 class="job-role">{T(e["role"])}</h3>',
            f'<p class="job-org">{T(e["org"])}</p>']
    if e.get("tagline"):
        body.append(f'<p class="job-tagline">{T(e["tagline"])}</p>')
    if e.get("note"):
        body.append(f'<p class="job-note">{T(e["note"])}</p>')
    items = list(e.get("bullets", [])) + ([] if print_mode else e.get("bullets_extra", []))
    if items:
        body.append(ul(items, "bullets"))
    if e.get("stack"):
        body.append(f'<p class="stack">{T(", ".join(e["stack"]))}</p>')
    return (f'<article class="{cls}">'
            f'<div class="job-when"><span class="job-period">{T(e["period"])}</span>{place}{link}</div>'
            f'<div class="job-body">{"".join(body)}</div></article>')


def experience_block(print_mode=False):
    jobs = [e for e in C.experience if not (print_mode and e.get("print") is False)]
    return '<div class="jobs">' + "".join(entry(e, print_mode) for e in jobs) + "</div>"


def featured_block(print_mode=False):
    f = C.featured
    metrics = "".join(f'<div><dt>{T(v)}</dt><dd>{T(l)}</dd></div>' for v, l in f["metrics"])
    links = "".join(f"<li>{A(u, l)}</li>" for u, l in f["links"])
    return (
        '<article class="feat">'
        '<header class="feat-head">'
        f'<h3 class="feat-title">{T(f["title"])}</h3>'
        f'<p class="place-tag">{T(f["result"])}</p>'
        f'<p class="feat-meta">{T(f["meta"])}</p></header>'
        f'<p class="feat-role">{T(f["role_line"])}</p>'
        f'<p class="feat-tagline">{T(f["tagline"])}</p>'
        f'{ul(f["bullets"], "bullets")}'
        f'<dl class="metrics">{metrics}</dl>'
        f'<ul class="feat-links">{links}</ul>'
        '</article>')


def other_block(print_mode=False):
    out = []
    for h in C.other_hackathons:
        photo = ""
        if not print_mode and exists(C.photos["lct"]):
            photo = (f'<figure class="lct"><img src="{C.photos["lct"]}" loading="lazy" '
                     f'alt="Артемий Корнилов с напарником на хакатоне «Лидеры цифровой трансформации»">'
                     f'<figcaption>{T(C.photos["lct_caption"])}</figcaption></figure>')
        out.append(
            '<article class="other">'
            '<div class="other-text">'
            f'<h3 class="other-title">{T(h["title"])} <span class="place-tag place-tag--soft">{T(h["result"])}</span></h3>'
            f'<p class="other-event">{T(h["event"])}</p>'
            f'<p class="other-desc">{T(h["text"])} {A(*h["url"])}</p>'
            f'</div>{photo}</article>')
    return "".join(out)


def stars_label(n):
    word = ("звезда" if n % 10 == 1 and n % 100 != 11 else
            "звезды" if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else "звёзд")
    return f"{n} {word} на GitHub"


def projects_block():
    rows = "".join(
        '<tr>'
        f'<th scope="row">{A(p["url"], p["title"])}'
        + (f'<span class="stars">{stars_label(p["stars"])}</span>' if p.get("stars") else "")
        + '</th>'
        f'<td>{T(p["text"])}</td>'
        f'<td class="proj-stack">{T(p["stack"])}</td></tr>'
        for p in C.projects)
    return f'<table class="projects"><tbody>{rows}</tbody></table>'


def skills_block():
    rows = "".join(
        f'<div class="skill"><dt>{T(g)}</dt><dd>{T(", ".join(items))}</dd></div>'
        for g, items in C.skills)
    langs = ", ".join(f"{n} — {lv}" for n, lv in C.languages)
    return (f'<dl class="skills">{rows}'
            f'<div class="skill"><dt>Языки</dt><dd>{T(langs)}</dd></div></dl>')


def education_block():
    e = C.education
    return (f'<div class="edu"><p class="edu-school">{T(e["school"])}</p>'
            f'<p>{T(e["degree"])}</p><p class="edu-period">{T(e["period"])}, {A(*e["url"])}</p></div>')


def signature_svg(cls="sig-chart"):
    """Две реальные точки: бейзлайн и итог. Ось 0–100%."""
    s = C.signature
    W, H, padx, top, bot = 320, 220, 56, 24, 28
    y = lambda v: top + (100 - v) / 100 * (H - top - bot)
    x0, x1 = padx, W - padx
    y0, y1 = y(s["before"]), y(s["after"])
    grid = "".join(
        f'<line x1="{x0 - 24}" x2="{x1 + 24}" y1="{y(v):.1f}" y2="{y(v):.1f}" class="g"/>'
        f'<text x="{x0 - 30}" y="{y(v) + 4:.1f}" class="gl" text-anchor="end">{v}</text>'
        for v in (0, 50, 100))
    return (
        f'<svg class="{cls}" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="Верных контр-тестов: бейзлайн {s["before"]}%, наш агент {s["after"]}%">'
        f'{grid}'
        f'<line x1="{x0}" y1="{y0:.1f}" x2="{x1}" y2="{y1:.1f}" class="slope"/>'
        f'<circle cx="{x0}" cy="{y0:.1f}" r="7" class="dot dot--before"/>'
        f'<circle cx="{x1}" cy="{y1:.1f}" r="9" class="dot dot--after"/>'
        f'<text x="{x0}" y="{H - 6}" text-anchor="middle" class="xl">{s["before_label"]}</text>'
        f'<text x="{x1}" y="{H - 6}" text-anchor="middle" class="xl">{s["after_label"]}</text>'
        '</svg>')


def portrait(cls):
    if not exists(C.photos["portrait"]):
        return f'<div class="{cls} {cls}--empty">{T(C.initials)}</div>'
    return (f'<div class="{cls}"><img src="{C.photos["portrait"]}" '
            f'alt="Артемий Корнилов"></div>')


# ── сайт ──────────────────────────────────────────────────────────────────────

def build_web():
    L, s = C.links, C.signature
    contacts = [A(*L["telegram"]), A(*L["email"]), A(*L["github"])]
    if C.phone_public:
        digits = "".join(ch for ch in C.phone if ch.isdigit())
        contacts.insert(0, f'<a href="tel:+{digits}">{T(C.phone)}</a>')
    contacts_html = "".join(f"<li>{c}</li>" for c in contacts)
    nav = [("opyt", "Опыт"), ("hackathons", "Хакатоны"), ("projects", "Проекты"),
           ("skills", "Навыки"), ("team", "Команда")]
    nav_html = "".join(f'<li><a href="#{i}">{T(t)}</a></li>' for i, t in nav)
    team_photo = ""
    if exists(C.photos["team"]):
        team_photo = (
            '<section class="finale" id="team" aria-label="Фото команды">'
            f'<figure><img src="{C.photos["team"]}" loading="lazy" '
            'alt="Команда Crows from HSE на награждении Хак-контеста ФКН × Авито, слайд «Второе место»">'
            f'<figcaption>{T(C.photos["team_caption"])}</figcaption></figure></section>')
    desc = T(C.summary)
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T(C.full_name)} — Data Science, Machine Learning, LLM</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{T(C.full_name)} — Data Science, Machine Learning, LLM">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{C.SITE_URL}/">
<meta property="og:image" content="{C.SITE_URL}/{C.photos["portrait"]}">
<meta name="theme-color" content="#2B44FF">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/Unbounded-700.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="assets/styles.css">
</head>
<body class="web">
<a class="skip" href="#main">К содержанию</a>

<header class="hero">
  <div class="hero-grid">
    <div class="hero-text">
      <p class="hero-for">Резюме для Avito Data Science Bootcamp</p>
      <h1 class="name"><span>{T(C.first_name)}</span> <span>{T(C.last_name)}</span></h1>
      <p class="hero-title">{T(C.title)}</p>
      <p class="hero-lead">{T(C.hero_tagline)}</p>
      <ul class="hero-contacts">{contacts_html}</ul>
      <p class="hero-actions">
        <a class="btn btn--solid" href="{C.PDF_FILE}" download>Скачать PDF</a>
        <a class="btn" href="{L["telegram"][0]}" target="_blank" rel="noopener">Написать в Telegram</a>
      </p>
    </div>
    {portrait("hero-photo")}
  </div>
</header>

<section class="sig" aria-labelledby="sig-h">
  <div class="sig-grid">
    <div class="sig-text">
      <h2 id="sig-h" class="sig-h">Агент, который ищет ошибки в&nbsp;чужих решениях</h2>
      <p class="sig-nums"><span class="num num--muted">{s["before"]}%</span>
        <span class="sig-arrow" aria-hidden="true"></span>
        <span class="num"><mark>{s["after"]}%</mark></span></p>
      <p class="sig-cap">{T(s["caption"])}. {T(s["source"])}, {T(C.featured["result"])}.</p>
    </div>
    {signature_svg()}
  </div>
</section>

<div class="page">
  <nav class="side" aria-label="Разделы">
    <ul class="side-nav">{nav_html}</ul>
    <dl class="side-facts">
      <div><dt>Город</dt><dd>{T(C.location)}</dd></div>
      <div><dt>Формат</dt><dd>{T(C.work_format)}</dd></div>
      <div><dt>Занятость</dt><dd>{T(C.availability)}</dd></div>
    </dl>
  </nav>

  <main id="main" class="main">
    <section class="block" id="summary" aria-labelledby="h-sum">
      <h2 class="h2" id="h-sum">Коротко</h2>
      <p class="lead">{T(C.summary)}</p>
      {points_block()}
    </section>

    <section class="block" id="opyt" aria-labelledby="h-exp">
      <h2 class="h2" id="h-exp">Опыт</h2>
      {experience_block()}
    </section>

    <section class="block" id="hackathons" aria-labelledby="h-hack">
      <h2 class="h2" id="h-hack">Хакатоны</h2>
      <p class="team-line">Выступаю с командой {A(C.team["url"][0], C.team["name"])}, {T(C.team["full"])}.</p>
      {featured_block()}
      {other_block()}
    </section>

    <section class="block" id="projects" aria-labelledby="h-proj">
      <h2 class="h2" id="h-proj">Проекты</h2>
      {projects_block()}
    </section>

    <section class="block block--split" id="skills" aria-labelledby="h-skills">
      <div>
        <h2 class="h2" id="h-skills">Навыки</h2>
        {skills_block()}
      </div>
      <div>
        <h2 class="h2">Образование</h2>
        {education_block()}
      </div>
    </section>
  </main>
</div>

{team_photo}

<footer class="foot">
  <p>{T(C.full_name)}, 2026. <a href="https://github.com/Artem-Kornilov-pro/Artem-Kornilov-pro.github.io">Исходники сайта</a></p>
</footer>
</body>
</html>
"""


# ── print-версия (две страницы A4) ────────────────────────────────────────────

def print_team_photo():
    if not exists(C.photos["team"]):
        return ""
    return (f'<figure class="p-team"><img src="assets/hackathon-print.jpg" alt="">'
            f'<figcaption>{T(C.photos["team_caption_short"])}</figcaption></figure>')


def build_print():
    L = C.links
    row1 = [T(C.location), T(C.work_format), T(C.phone)]
    row2 = [A(*L["telegram"]), A(*L["email"]), A(*L["github"])]
    contacts_html = "".join(
        '<ul class="p-contacts">' + "".join(f"<li>{c}</li>" for c in r) + "</ul>"
        for r in (row1, row2))
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>{T(C.full_name)} — резюме</title>
<meta name="author" content="{T(C.full_name)}">
<link rel="stylesheet" href="assets/styles.css">
<style>@page {{ size: A4; margin: 0; }}</style>
</head>
<body class="print">

<section class="sheet">
  <header class="p-head">
    <div>
      <h1 class="name"><span>{T(C.first_name)}</span> <span>{T(C.last_name)}</span></h1>
      <p class="hero-title">{T(C.title)}</p>
      <p class="p-target">{T(C.target)}</p>
      {contacts_html}
    </div>
    {portrait("p-photo")}
  </header>

  <h2 class="h2">Коротко</h2>
  <p class="lead">{T(C.summary)}</p>
  {points_block()}

  <h2 class="h2">Опыт</h2>
  {experience_block(print_mode=True)}
</section>

<section class="sheet">
  <h2 class="h2">Хакатоны <span class="h2-note">с командой {A(C.team["url"][0], C.team["name"])}</span></h2>
  {featured_block(print_mode=True)}
  {other_block(print_mode=True)}

  <h2 class="h2">Проекты</h2>
  {projects_block()}

  <div class="p-split">
    <div><h2 class="h2">Навыки</h2>{skills_block()}</div>
    <div><h2 class="h2">Образование</h2>{education_block()}{print_team_photo()}</div>
  </div>

  <footer class="p-foot">
    <span>{T(C.full_name)}, резюме для Avito Data Science Bootcamp</span>
    {A(C.SITE_URL + "/", "artem-kornilov-pro.github.io")}
  </footer>
</section>

</body>
</html>
"""


def main():
    (ROOT / "index.html").write_text(build_web(), encoding="utf-8")
    (ROOT / "resume.html").write_text(build_print(), encoding="utf-8")
    print("index.html и resume.html собраны")


if __name__ == "__main__":
    main()
