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
ASSETS = ROOT / "assets"

NB = "\u00a0"
_SHORT_WORDS = r"(?:в|с|на|по|за|до|из|у|и|о|к|не|ни|ко|со|об|от)"


def typograph(text):
    """Неразрывный пробел после коротких предлогов и союзов, перед словами после чисел."""
    text = re.sub(rf"(?<![\w»)])({_SHORT_WORDS}) (?=\S)", rf"\1{NB}", text)
    text = re.sub(r"(\d) (?=\d{3}(?!\d))", rf"\1{NB}", text)
    text = re.sub(r"(\d) (?=[a-zA-Zа-яё%]{1,14}(?!\w))", rf"\1{NB}", text)
    return text


def T(text):
    return typograph(html.escape(text, quote=False))


def link(url, label=None, cls=""):
    if label is None:
        url, label = url
    return (f'<a class="{cls}" href="{html.escape(url, quote=True)}" '
            f'target="_blank" rel="noopener">{T(label)}</a>')


def chips(items, cls="chips"):
    return f'<ul class="{cls}">' + "".join(f"<li>{T(i)}</li>" for i in items) + "</ul>"


def bullets(items):
    return '<ul class="bullets">' + "".join(f"<li>{T(i)}</li>" for i in items) + "</ul>"


def avatar(photo):
    """Портрет, если в assets/ лежит photo.jpg, иначе инициалы."""
    img = ('<img src="assets/photo.jpg" alt="" onerror="this.remove()">'
           if photo else "")
    return (f'<div class="avatar"><span class="avatar-initials">{T(C.initials)}</span>'
            f'{img}</div>')


def entry_html(e, print_mode=False):
    out = ['<article class="entry' + (" compact" if e.get("compact") else "") + '">']
    org = f' <span class="entry-org">· {T(e["org"])}</span>' if e.get("org") else ""
    out.append(f'<h3 class="entry-title">{T(e["role"])}{org}</h3>')
    meta = []
    if e.get("period"):
        meta.append(f'<span class="period">{T(e["period"])}</span>')
    if e.get("place"):
        meta.append(T(e["place"]))
    if e.get("url"):
        meta.append(link(e["url"], cls="entry-link"))
    if meta:
        out.append('<p class="entry-meta">' + join_meta(meta) + "</p>")
    if e.get("tagline") and not (print_mode and e.get("tagline_web_only")):
        out.append(f'<p class="tagline">{T(e["tagline"])}</p>')
    if e.get("note"):
        out.append(f'<p class="note">{T(e["note"])}</p>')
    items = list(e.get("bullets", []))
    if not print_mode:
        items += e.get("bullets_extra", [])
    if items:
        out.append(bullets(items))
    if e.get("stack"):
        out.append(chips(e["stack"]))
    out.append("</article>")
    return "".join(out)


def join_meta(parts):
    return '<span class="sep">·</span>'.join(parts)


def section_title(title, level=2, cls="sec"):
    return f'<h{level} class="{cls}">{T(title)}</h{level}>'


# ── общий контент ──────────────────────────────────────────────────────────────

def summary_block():
    points = "".join(f"<li><b>{T(h)}:</b> {T(t)}</li>" for h, t in C.summary_points)
    return f'<p class="lead">{T(C.summary)}</p><ul class="points">{points}</ul>'


def experience_block(print_mode=False):
    visible = [e for e in C.experience if not (print_mode and e.get("print") is False)]
    return "".join(entry_html(e, print_mode) for e in visible)


def education_block(level=2):
    e = C.education[0]
    url = f'<p class="edu-link">{link(e["url"])}</p>' if e.get("url") else ""
    note = f'<p class="edu-note">{T(e["note"])}</p>' if e.get("note") else ""
    return (
        '<article class="edu">'
        '<div class="edu-mark" aria-hidden="true">ВШЭ</div>'
        '<div class="edu-body">'
        f'{section_title(e["school"], level, "edu-school")}'
        f'<p class="edu-degree">{T(e["degree"])}</p>'
        f'<p class="edu-meta"><span class="period">{T(e["period"])}</span></p>'
        f"{note}{url}</div></article>"
    )


def featured_block(print_mode=False):
    f = C.featured
    items = list(f["bullets"]) + ([] if print_mode else f.get("bullets_extra", []))
    links = "".join(link(u, l, "featured-link") for u, l in f["links"])
    metrics = "".join(
        f'<div class="metric"><div class="metric-value">{T(v)}</div>'
        f'<div class="metric-label">{T(l)}</div></div>'
        for v, l in f["metrics"])
    badge = f'<span class="result-badge">{T(f["result"])}</span>' if f.get("result") else ""
    role = (f'<p class="featured-role">{T(f["role_line"])}</p>'
            if f.get("role_line") and print_mode else "")
    return (
        '<article class="featured">'
        f'<div class="featured-head"><h3 class="featured-title">{T(f["title"])}{badge}</h3>'
        f'<p class="featured-meta">{T(f["meta"])}</p></div>'
        f"{role}"
        f'<p class="tagline">{T(f["tagline"])}</p>'
        f'{bullets(items)}'
        f'<div class="metrics">{metrics}</div>'
        f'<p class="featured-links">{links}</p>'
        "</article>"
    )


def other_hackathons_block():
    out = []
    for h in C.other_hackathons:
        out.append(
            '<article class="mini">'
            f'<h4 class="mini-title">{T(h["title"])} <span class="mini-event">{T(h["event"])}</span></h4>'
            f'<p class="mini-text">{T(h["text"])} {link(h["url"], cls="entry-link")}</p>'
            "</article>")
    return "".join(out)


def projects_block(print_mode=False):
    out = []
    for p in C.projects:
        if print_mode and not p.get("print", True):
            continue
        stack = ", ".join(p["stack"])
        out.append(
            '<article class="project">'
            f'<h4 class="project-title">{T(p["title"])} {link(p["url"], cls="entry-link")}</h4>'
            f'<p class="project-text">{T(p["text"])}</p>'
            f'<p class="project-stack">{T(stack)}</p>'
            "</article>")
    return '<div class="projects-grid">' + "".join(out) + "</div>"


def team_line():
    team = C.team
    return (f'<p class="team-line">{link(team["url"], cls="team-name")} — {T(team["full"])}. '
            f'{T(team["role"])}.</p>')


def skills_block(level=3, cls="skills", print_mode=False):
    if print_mode:  # в PDF — строками, а не плашками: компактнее
        lines = []
        for g, items in C.skills:
            row = ", ".join(f'<span class="nw">{T(i)}</span>' for i in items)
            lines.append(f'<p class="p-skill"><b>{T(g)}</b>: {row}</p>')
        return "".join(lines)
    groups = "".join(
        f'<div class="skill-group">{section_title(g, level, "skill-title")}{chips(items)}</div>'
        for g, items in C.skills)
    return f'<div class="{cls}">{groups}</div>'


def languages_block(level=3):
    rows = "".join(
        f'<li><span>{T(name)}</span><span class="lang-level">{T(level_)}</span></li>'
        for name, level_ in C.languages)
    return (f'{section_title("Языки", level, "skill-title")}'
            f'<ul class="languages">{rows}</ul>')


def contacts_block():
    L = C.links
    rows = [("Telegram", L["telegram"]), ("Email", L["email"]),
            ("GitHub", L["github"]), ("Команда", L["team"])]
    if C.phone_public:
        rows.insert(0, ("Телефон", (f"tel:+7{''.join(ch for ch in C.phone if ch.isdigit())[1:]}", C.phone)))
    items = "".join(f'<li><span class="label">{T(k)}</span>{link(u, l, "contact")}</li>'
                    for k, (u, l) in rows)
    place = f'<li><span class="label">Город</span><span>{T(C.location)}</span></li>'
    fmt = f'<li><span class="label">Формат</span><span>{T(C.work_format)}</span></li>'
    return f'<ul class="contacts">{items}{place}{fmt}</ul>'


# ── сайт ──────────────────────────────────────────────────────────────────────

def build_web(photo, hack_photo):
    L = C.links
    badges = "".join(f"<li>{T(b)}</li>" for b in C.badges)
    highlights = "".join(
        f'<div class="highlight"><div class="highlight-value">{T(v)}</div>'
        f'<div class="highlight-label">{T(l)}</div></div>'
        for v, l in C.highlights)
    team = C.team
    figure = (
        '<figure class="hack-photo"><img src="assets/hackathon.jpg" '
        f'alt="Команда Crows from HSE на Хак-контесте ФКН × Авито" '
        'onerror="this.parentNode.remove()">'
        "<figcaption>Команда Crows from HSE на награждении</figcaption></figure>"
        if hack_photo else "")
    description = C.summary
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T(C.full_name)} — Data Science, Machine Learning, LLM</title>
<meta name="description" content="{T(description)}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{T(C.full_name)} — Data Science, Machine Learning, LLM">
<meta property="og:description" content="{T(description)}">
<meta property="og:url" content="{C.SITE_URL}/">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body class="web">

<header class="hero">
  <div class="hero-inner">
    <div class="hero-text">
      <p class="hero-kicker">Резюме · Avito Data Science Bootcamp</p>
      <h1>{T(C.full_name)}</h1>
      <p class="hero-title">{T(C.title)}</p>
      <p class="hero-tagline">{T(C.hero_tagline)}</p>
      <ul class="badges">{badges}</ul>
      <div class="cta no-print">
        <a class="btn btn-primary" href="{C.PDF_FILE}" download>Скачать PDF</a>
        <a class="btn btn-ghost" href="{L["telegram"][0]}">Написать в Telegram</a>
        <a class="btn btn-ghost" href="{L["github"][0]}">GitHub</a>
      </div>
    </div>
    {avatar(photo)}
  </div>
</header>

<div class="layout">
  <aside class="side">
    <section class="card">
      {section_title("Контакты")}
      {contacts_block()}
    </section>
    <section class="card">
      {section_title("Навыки")}
      {skills_block()}
      {languages_block()}
    </section>
  </aside>

  <main class="main">
    <section class="card" id="summary">
      {section_title("Коротко")}
      {summary_block()}
      <div class="highlights">{highlights}</div>
    </section>

    <section class="card" id="education">
      {section_title("Образование")}
      {education_block()}
    </section>

    <section class="card" id="experience">
      {section_title("Опыт")}
      <div class="entries">{experience_block()}</div>
    </section>

    <section class="card" id="hackathons">
      {section_title("Хакатоны и командные проекты")}
      {team_line()}
      {featured_block()}
      {figure}
      {other_hackathons_block()}
    </section>

    <section class="card" id="projects">
      {section_title("Избранные проекты")}
      {projects_block()}
    </section>
  </main>
</div>

<footer class="footer">
  <p>© 2026 {T(C.full_name)}. <a href="https://github.com/Artem-Kornilov-pro/Artem-Kornilov-pro.github.io">Исходники и PDF на GitHub</a></p>
</footer>

</body>
</html>
"""


# ── print-версия (две страницы A4) ────────────────────────────────────────────

def build_print(photo):
    L = C.links
    langs_line = "".join(f'<span class="sep">·</span>{T(n)} — {T(lv)}' for n, lv in C.languages)
    contact = [
        f'<span class="period">{T(C.location)}</span>',
        T(C.work_format),
        link(L["telegram"][0], L["telegram"][1]),
        link(L["email"][0], L["email"][1]),
        f'<span>{T(C.phone)}</span>',
        link(L["github"]),
        link(L["team"]),
    ]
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
  <header class="p-header">
    <div class="p-header-text">
      <h1>{T(C.full_name)}</h1>
      <p class="p-title">{T(C.title)}</p>
      <p class="p-target">{T(C.target)}</p>
      <p class="p-contacts">{join_meta(contact)}</p>
    </div>
    {avatar(photo) if photo else ""}
  </header>

  {section_title("Коротко", 2, "p-sec")}
  {summary_block()}

  {section_title("Опыт", 2, "p-sec")}
  <div class="entries">{experience_block(print_mode=True)}</div>
</section>

<section class="sheet">
  {section_title("Хакатоны и командные проекты", 2, "p-sec")}
  {featured_block(print_mode=True)}
  {other_hackathons_block()}

  {section_title("Избранные проекты", 2, "p-sec")}
  {projects_block(print_mode=True)}

  <div class="p-two">
    <div>
      {section_title("Образование", 2, "p-sec")}
      {education_block(3)}
    </div>
    <div>
      {section_title("Навыки", 2, "p-sec")}
      {skills_block(3, print_mode=True)}
      <p class="p-langs"><b>Языки</b>{langs_line}</p>
    </div>
  </div>

  <footer class="p-footer">
    <span>{T(C.full_name)} · резюме для Avito Data Science Bootcamp</span>
    <span>{link(C.SITE_URL + "/", "artem-kornilov-pro.github.io")}</span>
  </footer>
</section>

</body>
</html>
"""


def main():
    photo = (ASSETS / "photo.jpg").exists()
    hack_photo = (ASSETS / "hackathon.jpg").exists()
    (ROOT / "index.html").write_text(build_web(photo, hack_photo), encoding="utf-8")
    (ROOT / "resume.html").write_text(build_print(photo), encoding="utf-8")
    print("index.html и resume.html собраны"
          + ("" if photo else " (фото: assets/photo.jpg не найден — показываются инициалы)"))


if __name__ == "__main__":
    main()
