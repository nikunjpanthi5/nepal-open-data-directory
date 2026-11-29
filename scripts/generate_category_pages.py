#!/usr/bin/env python3
"""Generate static, indexable category pages and sitemap from datasets.json."""
import html
import json
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, tostring

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://data.nikunjapanthi.com.np"
CATALOGUE = ROOT / "metadata" / "datasets.json"

CATEGORIES = {
    "agriculture": ("Agriculture datasets", "Crops, livestock, land use, irrigation, food systems and agricultural statistics for Nepal."),
    "demographics": ("Demographics datasets", "Census, population, households, migration, age structure, language and social indicators for Nepal."),
    "economics": ("Economics datasets", "GDP, inflation, prices, trade, employment, remittances, public finance and economic indicators for Nepal."),
    "education": ("Education datasets", "Schools, universities, enrolment, literacy, examinations, teachers and education outcomes in Nepal."),
    "healthcare": ("Healthcare and public health datasets", "Health facilities, disease surveillance, health services, mortality, nutrition and public-health indicators for Nepal."),
    "climate": ("Climate datasets", "Weather, rainfall, temperature, climate, hydrology, air quality, forests and environmental observations for Nepal."),
    "disaster-management": ("Disaster management datasets", "Earthquakes, floods, landslides, fires, exposure, vulnerability, damage and disaster-risk datasets for Nepal."),
    "geospatial": ("Geospatial datasets", "Administrative boundaries, GIS layers, elevation, roads, buildings, land cover and geographic reference data for Nepal."),
    "government": ("Government datasets", "Budgets, public expenditure, policies, public services, procurement and administrative records for Nepal."),
    "tourism": ("Tourism datasets", "Tourist arrivals, destinations, trekking routes, accommodation, heritage sites and tourism indicators for Nepal."),
    "ai-ml-nlp": ("AI, machine learning and Nepali NLP datasets", "Nepal-related text, speech, OCR, handwriting, image and machine-learning datasets.")
}

def esc(value):
    return html.escape(str(value or ""), quote=True)

def render_record(record):
    title = esc(record.get("title"))
    description = esc(record.get("description"))
    publisher = esc(record.get("publisher"))
    source = esc(record.get("source_url"))
    download = esc(record.get("download_url"))
    coverage = esc(record.get("geographic_coverage") or "Not specified")
    period = esc(record.get("temporal_coverage") or "Not specified")
    fmt = esc(record.get("format") or "Not specified")
    access = esc(record.get("access_status") or "Unknown")
    notes = esc(record.get("access_notes") or "Check the publisher's terms before reuse.")
    licence = esc(record.get("license") or "Unknown")
    links = f'<a href="{source}" rel="noopener noreferrer">Publisher source</a>'
    if download:
        links += f' · <a href="{download}" rel="noopener noreferrer">Access resource</a>'
    return f"""<article class="record">
<h2>{title}</h2><p>{description}</p>
<dl><div><dt>Publisher</dt><dd>{publisher}</dd></div><div><dt>Geographic coverage</dt><dd>{coverage}</dd></div><div><dt>Period</dt><dd>{period}</dd></div><div><dt>Format</dt><dd>{fmt}</dd></div><div><dt>Access</dt><dd>{access}</dd></div><div><dt>Licence</dt><dd>{licence}</dd></div></dl>
<p class="notes">{notes}</p><p class="links">{links}</p>
</article>"""

def main():
    records = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    ROOT.joinpath("datasets").mkdir(exist_ok=True)
    sitemap_urls = [BASE + "/", BASE + "/datasets/"]
    for slug, (title, description) in CATEGORIES.items():
        selected = [r for r in records if r.get("category") == slug]
        page_title = f"{title} | Nepal Open Data Directory"
        canonical = f"{BASE}/datasets/{slug}/"
        robots = "index,follow" if selected else "noindex,follow"
        if selected:
            sitemap_urls.append(canonical)
        cards = "\n".join(render_record(r) for r in selected)
        if not cards:
            cards = '<p class="empty">No reviewed catalogue records are currently listed in this category. Check back as the directory grows.</p>'
        page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{esc(description)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}"><meta name="theme-color" content="#173d32">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(page_title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:url" content="{canonical}">
<title>{esc(page_title)}</title>
<style>
:root{{color-scheme:light;--ink:#1d2925;--muted:#66736d;--green:#214f40;--line:#e3e8e4;--paper:#f7f8f6}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:15px/1.65 system-ui,-apple-system,"Segoe UI",sans-serif}}
header{{background:#fff;border-bottom:1px solid var(--line)}}.wrap{{width:min(900px,calc(100% - 36px));margin:auto}}nav{{padding:18px 0}}nav a,.links a{{color:var(--green);font-weight:650;text-decoration:none}}main{{padding:48px 0 72px}}.eyebrow{{color:var(--green);font-size:11px;font-weight:750;letter-spacing:.1em;text-transform:uppercase}}h1{{font-size:clamp(32px,5vw,46px);line-height:1.12;letter-spacing:-.04em;margin:10px 0}}.intro{{color:var(--muted);max-width:700px}}.count{{font-size:12px;color:var(--muted);margin:26px 0 12px}}.record{{background:#fff;border:1px solid var(--line);border-radius:8px;padding:20px;margin:12px 0}}h2{{font-size:18px;margin:0}}.record>p{{color:var(--muted);font-size:13px}}dl{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:18px 0}}dt{{font-size:10px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}}dd{{margin:2px 0 0;font-size:12px}}.notes{{padding:10px 12px;background:#f3f6f3;border-left:2px solid #9bb6a4}}.links{{margin-bottom:0}}.empty{{padding:24px;background:#fff;border:1px solid var(--line);border-radius:8px;color:var(--muted)}}footer{{padding:22px 0;background:#173d32;color:#e5eee8;font-size:12px}}footer a{{color:#fff}}@media(max-width:560px){{dl{{grid-template-columns:1fr}}}}
</style></head><body><header><div class="wrap"><nav><a href="/">← Nepal Open Data Directory</a></nav></div></header>
<main class="wrap"><p class="eyebrow">Dataset category</p><h1>{esc(title)}</h1><p class="intro">{esc(description)}</p>
<p class="count">{len(selected)} reviewed catalogue record(s)</p>{cards}
<p class="intro">This directory links to original publishers. Access to a resource does not automatically grant permission to redistribute or reuse it. Always read the publisher's terms.</p></main>
<footer><div class="wrap">Nepal Open Data Directory · <a href="https://github.com/nikunjpanthi5/nepal-open-data-directory">Contribute or report a correction</a></div></footer>
</body></html>
"""
        target = ROOT / "datasets" / slug / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8")

    urlset = Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for url in sitemap_urls:
        SubElement(urlset, "url").append(Element("loc"))
        urlset[-1][0].text = url
    xml = tostring(urlset, encoding="unicode")
    ROOT.joinpath("sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + xml + "\n", encoding="utf-8")
    print(f"Generated {len(CATEGORIES)} category pages; {len(sitemap_urls)-1} populated categories added to sitemap.")

if __name__ == "__main__":
    main()
