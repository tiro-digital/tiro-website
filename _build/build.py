"""Builds the inner pages of tirodigital.co.za from one template.

    python _build/build.py

Writes insights/index.html, one insights/<slug>/index.html per article,
health-check/index.html, sitemap.xml and robots.txt. index.html stays hand-written;
the footer of every generated page is copied from it, so the two never drift.
Folders starting with "_" are not published by GitHub Pages.
"""
import html, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from content import ARTICLES, HEALTH_CHECK  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://tirodigital.co.za"
ORG = {"@type": "Organization", "name": "Tiro Digital", "url": SITE + "/",
       "logo": SITE + "/assets/apple-touch-icon.png"}

index = (ROOT / "index.html").read_text(encoding="utf-8")
FOOTER = re.search(r"<footer>.*?</footer>", index, re.S).group(0).replace('href="#top"', 'href="/"')
FOOTER = FOOTER.replace("Tiro Digital, back to top", "Tiro Digital, home")

NAV = [("/#services", "Services", None), ("/health-check/", "Health check", "health"),
       ("/insights/", "Insights", "insights"), ("/#approach", "Approach", None)]


def header(active):
    links = "\n".join(
        f'      <a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a>' for h, t, k in NAV)
    return f"""<header>
  <div class="wrap nav">
    <a href="/" aria-label="Tiro Digital home"><img src="/assets/logo-reversed.svg" alt="Tiro Digital" width="170" height="34"></a>
    <nav>
{links}
      <a class="btn btn-primary" href="/#contact">Talk to us</a>
    </nav>
  </div>
</header>"""


def page(path, title, desc, body, active, schema):
    url = SITE + path
    ld = json.dumps(schema, ensure_ascii=False, indent=1)
    return f"""<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{'article' if active == 'insights' and path != '/insights/' else 'website'}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B2440">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Inter+Tight:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>

{header(active)}

<main id="top">
{body}
</main>

{FOOTER}

<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def nice_date(iso):
    y, m, d = iso.split("-")
    months = "January February March April May June July August September October November December".split()
    return f"{int(d)} {months[int(m) - 1]} {y}"


CTA = """<div class="cta-box">
  <div><h2>Want this checked on your own data?</h2><p>Our data string health check finds what Treasury will reject and what the auditors will find, at a fixed fee agreed before we start.</p></div>
  <a class="btn btn-primary" href="/health-check/">See the health check</a>
</div>"""


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", rel)


pages = [("/", "2026-12-02", "1.0")]

# ---- articles
for a in ARTICLES:
    path = f"/insights/{a['slug']}/"
    body = f"""  <section class="page-hero on-dark">
    <div class="wrap">
      <p class="crumbs"><a href="/insights/">Insights</a> · {html.escape(a['topic'])}</p>
      <h1>{a['h1']}</h1>
      <p class="lead">{html.escape(a['lede'])}</p>
      <p class="meta">Tiro Digital · {nice_date(a['date'])} · {a['minutes']} min read</p>
    </div>
  </section>
  <section>
    <div class="wrap">
      <article class="prose">
{a['body']}
<p class="note">General guidance only, not advice on any municipality's specific circumstances. Deadlines and requirements are set by the MFMA, its regulations and National Treasury circulars, which change: confirm the current version before relying on a date or threshold.</p>
{CTA}
      </article>
    </div>
  </section>"""
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"],
              "description": a["lede"], "datePublished": a["date"], "dateModified": a["date"],
              "author": ORG, "publisher": ORG, "mainEntityOfPage": SITE + path,
              "image": SITE + "/assets/og-image.png", "inLanguage": "en-ZA"}
    write(f"insights/{a['slug']}/index.html",
          page(path, f"{a['title']} | Tiro Digital", a["lede"], body, "insights", schema))
    pages.append((path, a["date"], "0.7"))

# ---- insights index
cards = "\n".join(f"""        <a class="post" href="/insights/{a['slug']}/">
          <span class="eyebrow">{html.escape(a['topic'])}</span>
          <h2>{html.escape(a['title'])}</h2>
          <p>{html.escape(a['lede'])}</p>
          <span class="more">Read · {a['minutes']} min →</span>
        </a>""" for a in ARTICLES)
body = f"""  <section class="page-hero on-dark">
    <div class="wrap">
      <div class="eyebrow">Insights</div>
      <h1>Practical notes on <span>municipal finance.</span></h1>
      <p class="lead">Short, plain-language guides for CFOs, budget offices, finance teams and councillors: mSCOA data strings, MFMA reporting, budgeting and oversight.</p>
    </div>
  </section>
  <section class="mist">
    <div class="wrap">
      <div class="posts">
{cards}
      </div>
    </div>
  </section>"""
schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Insights | Tiro Digital",
          "url": SITE + "/insights/", "publisher": ORG,
          "hasPart": [{"@type": "Article", "headline": a["title"], "url": f"{SITE}/insights/{a['slug']}/"} for a in ARTICLES]}
write("insights/index.html", page("/insights/", "Insights | Tiro Digital",
      "Practical guides to mSCOA, MFMA reporting, municipal budgeting and council oversight from Tiro Digital.",
      body, "insights", schema))
pages.append(("/insights/", max(a["date"] for a in ARTICLES), "0.8"))

# ---- health check
h = HEALTH_CHECK
schema = {"@context": "https://schema.org", "@type": "Service", "name": h["title"],
          "serviceType": "mSCOA data string diagnostic", "provider": ORG, "areaServed": "ZA",
          "audience": {"@type": "Audience", "audienceType": "South African municipalities"},
          "description": h["lede"], "url": SITE + "/health-check/"}
write("health-check/index.html", page("/health-check/", h["page_title"], h["lede"], h["body"], "health", schema))
pages.append(("/health-check/", h["date"], "0.9"))

# ---- sitemap + robots
urls = "\n".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{d}</lastmod><priority>{pr}</priority></url>" for p, d, pr in pages)
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
