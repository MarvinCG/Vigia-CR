"""Monitor de buenas noticias e inteligencia artificial sobre Costa Rica.

Corre sin dependencias externas (solo librería estándar de Python 3.10+).
Uso:  python scraper/monitor.py            -> busca en internet y actualiza data/items.json
      python scraper/monitor.py --fixture  -> usa datos de ejemplo (para probar sin red)
      python scraper/monitor.py --reset    -> borra los datos guardados antes de buscar
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import config  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
ITEMS_FILE = DATA / "items.json"
UA = "Mozilla/5.0 (VigiaCR monitor; +https://github.com/MarvinCG/Vigia-CR)"


def rx(words) -> re.Pattern:
    return re.compile("|".join(r"\b" + w for w in words), re.IGNORECASE)


MENTION = rx(config.MUST_MENTION)
NEGATIVE = rx(config.NEGATIVE)
POSITIVE = rx(config.POSITIVE)
TOPICS = [(re.compile(r"\b" + k, re.IGNORECASE), v) for k, v in config.TOPICS.items()]


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def fetch(url: str, timeout: int = 25) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def clean(text: str) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    return re.sub(r"\s+", " ", text).strip()


def google_news(query: str, lang: str) -> list[dict]:
    hl, gl, ceid = config.EDITIONS[lang]
    q = urllib.parse.quote(query)
    url = f"https://news.google.com/rss/search?q={q}+when:14d&hl={hl}&gl={gl}&ceid={ceid}"
    root = ET.fromstring(fetch(url))
    out = []
    for it in root.iter("item"):
        source = clean(it.findtext("source", ""))
        title = clean(it.findtext("title", ""))
        if source and title.endswith(" - " + source):  # Google agrega " - Medio" al título
            title = title[: -len(source) - 3]
        try:
            date = parsedate_to_datetime(it.findtext("pubDate", "")).astimezone(timezone.utc).isoformat()
        except Exception:
            date = now_iso()
        out.append({
            "title": title, "url": it.findtext("link", ""), "source": source,
            "summary": clean(it.findtext("description", "")), "date": date,
        })
    return out[: config.MAX_PER_QUERY]


def accept(item: dict) -> bool:
    text = f"{item['title']} {item.get('summary', '')}"
    if not MENTION.search(text):
        return False
    # Las buenas noticias no pueden tener palabras negativas en el título
    if item["category"] == "felices":
        if NEGATIVE.search(item["title"]):
            return False
        # Debe tener algo positivo: una palabra positiva o un tema "bueno"
        topics = {label for pat, label in TOPICS if pat.search(f" {text} ")}
        if not (POSITIVE.search(item["title"]) or topics & config.GOOD_TOPICS):
            return False
    return True


def classify(item: dict) -> dict:
    text = f" {item['title']} {item.get('summary', '')} "
    item["topics"] = sorted({label for pat, label in TOPICS if pat.search(text)})
    pos = len(POSITIVE.findall(item["title"]))
    item["score"] = pos * 2 + len(item["topics"])
    item["highlight"] = pos > 0
    return item


def item_id(title: str) -> str:
    # Por título normalizado: la misma noticia en varios medios cuenta una sola vez
    norm = re.sub(r"[^a-z0-9áéíóúñü]+", " ", title.lower()).strip()
    return hashlib.sha1(norm.encode()).hexdigest()[:16]


def run(fixture: bool = False, reset: bool = False) -> None:
    DATA.mkdir(exist_ok=True)
    stored = {"items": []} if reset or not ITEMS_FILE.exists() else json.loads(ITEMS_FILE.read_text(encoding="utf-8"))
    items = {i["id"]: i for i in stored["items"]}
    found: list[dict] = []

    if fixture:
        found = json.loads((ROOT / "scraper" / "fixture.json").read_text(encoding="utf-8"))
    else:
        for cat, lang, q in config.QUERIES:
            try:
                for r in google_news(q, lang):
                    r.update(category=cat, lang=lang, query=q)
                    found.append(r)
                print(f"  ok  [{lang}] {q}")
            except Exception as e:
                print(f"  !   [{lang}] {q}: {e}")

    added = skipped = 0
    for r in found:
        iid = item_id(r["title"])
        if iid in items:
            continue
        if not accept(r):
            skipped += 1
            continue
        r["id"] = iid
        r["first_seen"] = now_iso()
        items[iid] = classify(r)
        added += 1

    ordered = sorted(items.values(), key=lambda i: i.get("date", ""), reverse=True)[: config.MAX_ITEMS]
    payload = {
        "updated": now_iso(),
        "count": len(ordered),
        "by_category": {c: sum(1 for i in ordered if i["category"] == c) for c in ("felices", "ia")},
        "by_lang": {l: sum(1 for i in ordered if i.get("lang") == l) for l in config.EDITIONS},
        "items": ordered,
    }
    ITEMS_FILE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Nuevas: {added} | Descartadas: {skipped} | Total: {len(ordered)}")


if __name__ == "__main__":
    run(fixture="--fixture" in sys.argv, reset="--reset" in sys.argv)
