#!/usr/bin/env python3
"""知日音乐官网构建脚本：生成中文版（/）和日文版（/ja/）到 _site/。

用法：
  python3 build.py                              本地构建
  SITE_URL=https://example.com python3 build.py 写入 canonical、hreflang、sitemap
  NOINDEX=1 python3 build.py                    预览环境，禁止收录
  SITE_PREFIX=/repo python3 build.py            部署在子路径时
"""
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

import pages
import stories
from datetime import date

ROOT = Path(__file__).parent
OUT = ROOT / "_site"
SITE_URL = os.environ.get("SITE_URL", "").rstrip("/")
PREFIX = os.environ.get("SITE_PREFIX", "").rstrip("/")
NOINDEX = os.environ.get("NOINDEX") == "1"
# 咨询表单提交到 CRM（chinichi_OS）的接口地址。为空时咨询页不显示表单。
# 接口上线后把地址填到 DEFAULT_LEAD_ENDPOINT；临时覆盖用环境变量 LEAD_ENDPOINT。
DEFAULT_LEAD_ENDPOINT = "https://chinichi-os.com/api/public/web-lead"
pages.LEAD_ENDPOINT = os.environ.get("LEAD_ENDPOINT", DEFAULT_LEAD_ENDPOINT)
FORM_ANCHOR = "#form" if pages.LEAD_ENDPOINT else ""


def form_link(L, u, slug):
    """页尾咨询区的「在线留言」按钮：有表单时才显示；咨询页本身不重复放。"""
    if not pages.LEAD_ENDPOINT or slug == "contact":
        return ""
    return f'<a class="btn" href="{u("contact")}#form">{L("在线留言，老师联系你 →", "フォームで相談する →")}</a>'

LANGS = {"zh": ("", "zh-CN"), "ja": ("/ja", "ja")}

# 企业微信「联系我」二维码：qr/map.json 记录「线上页面路径 → static/qr/ 下的图片文件名」。
# 每个页面一张码，扫码加好友后 CRM 能知道是从哪个页面来的。没有这个文件或没有对应页面时不显示二维码。
QR_MAP = json.loads((ROOT / "qr/map.json").read_text(encoding="utf-8")) if (ROOT / "qr/map.json").exists() else {}


# 企业微信「联系我」二维码的总开关。2026-11-29 用户要求先撤下：扫码后好友在成员侧没加成，访客发消息会失败，线索也进不了 CRM。
# 图片和 qr/map.json 都留着，修通后改回 True 即可恢复。
QR_ON = False


def qr_block(L, lang, slug):
    if not QR_ON:
        return ""
    base = "/music" + LANGS[lang][0] + "/"
    name = QR_MAP.get(base + (slug + "/" if slug else ""))
    if not name and slug.startswith(("guide/", "stories/")):
        # 还没单独建码的内页先用上一级（经验谈与指南列表页）的码，和主站的规则一致
        name = QR_MAP.get(base + "stories/")
    if not name or not (ROOT / "static/qr" / name).exists():
        return ""
    return (f'<figure class="qr"><img src="{PREFIX}/static/qr/{name}" width="160" height="160" loading="lazy" '
            f'alt="{L("知日音乐企业微信二维码", "知日音楽 WeChat（企業微信）QRコード")}">'
            f'<figcaption>{L("微信扫码，直接问老师", "WeChatで相談（QRコード）")}</figcaption></figure>')


LOGO = ('<svg aria-hidden="true" viewBox="0 0 100 100"><circle cx="50" cy="50" r="40" fill="none" stroke="currentColor" '
        'stroke-width="14" stroke-dasharray="2.6 4.4" transform="rotate(-70 50 50)"/></svg>')


WEB_CONFIG = """<?xml version="1.0" encoding="utf-8"?>
<!-- 知日音乐官网（静态）在 IIS 子目录下的配置：默认打开 index.html，让 webp 图片和 woff2 字体能被下载 -->
<configuration>
  <system.webServer>
    <defaultDocument enabled="true"><files><remove value="index.html" /><add value="index.html" /></files></defaultDocument>
    <staticContent>
      <remove fileExtension=".webp" /><mimeMap fileExtension=".webp" mimeType="image/webp" />
      <remove fileExtension=".woff2" /><mimeMap fileExtension=".woff2" mimeType="font/woff2" />
      <remove fileExtension=".svg" /><mimeMap fileExtension=".svg" mimeType="image/svg+xml" />
      <!-- 网页不缓存（改版后马上能看到），静态文件在下面的 location 里设 30 天 -->
      <clientCache cacheControlMode="DisableCache" />
    </staticContent>
    <!-- 用 File 方式才会保留 404 状态码；ExecuteURL 在这台主机上会变成 200 -->
    <httpErrors errorMode="Custom" existingResponse="Replace">
      <remove statusCode="404" subStatusCode="-1" /><error statusCode="404" path="404.html" responseMode="File" />
    </httpErrors>
  </system.webServer>
  <location path="static">
    <system.webServer>
      <staticContent><clientCache cacheControlMode="UseMaxAge" cacheControlMaxAge="30.00:00:00" /></staticContent>
    </system.webServer>
  </location>
</configuration>
"""


def make_helpers(lang):
    def L(zh, ja):
        return zh if lang == "zh" else ja

    def u(path, raw=False):
        if raw:
            return f"{PREFIX}/{path}"
        return f"{PREFIX}{LANGS[lang][0]}/{path + '/' if path else ''}"
    return L, u


def url_for(lang, slug):
    return f"{PREFIX}{LANGS[lang][0]}/{slug + '/' if slug else ''}"


def header(L, u, lang, slug, nav, solid):
    other = "ja" if lang == "zh" else "zh"
    links = "".join(
        f'<a href="{u(s)}"{" aria-current=page" if s == slug or (s == "stories" and slug.startswith(("stories/", "guide/"))) else ""}>{name}</a>'
        for s, name in nav if s not in ("", "contact", "faq", "about"))  # 常见问题只放页脚，给「指南」让出位置
    return f'''<header class="hd{" solid" if solid else ""}">
<a class="logo" href="{u("")}" aria-label="{L("CHIMUSIC 知日音乐 首页", "CHIMUSIC 知日音楽 ホーム")}">{LOGO}<span>CHIMUSIC</span><small>{L("知日音乐", "知日音楽")}</small></a>
<nav class="nav" aria-label="{L("主导航", "メインナビゲーション")}"><span class="nl">{links}<a class="lang" href="{url_for(other, slug)}" lang="{LANGS[other][1]}" hreflang="{LANGS[other][1]}">{L("日本語", "中文")}</a></span><a class="cta" href="{u("contact")}{FORM_ANCHOR}">{L("免费咨询", "無料相談")}</a></nav>
</header>'''


# site.js 有 30 天缓存，版本号跟着它自己的内容走（以前借用 css 的，只改 js 时访客拿不到新版）
INDEXNOW_KEY = "915a64b77bc140de116c89d8033b1e50"  # IndexNow 密钥，本来就是公开的
JS_V = hashlib.md5((ROOT / "static/site.js").read_bytes()).hexdigest()[:8]


def meta_desc(desc, limit=120):
    """搜索摘要用的描述：超过 limit 字时按句子截短（页面上的导语仍然显示全文）。"""
    if len(desc) <= limit:
        return desc
    out = ""
    for s in re.findall(r"[^。]+。?", desc):
        if out and len(out) + len(s) > limit:
            break
        out += s
    return out


def render(lang, slug, nav, en, title, desc, body, css_v):
    L, u = make_helpers(lang)
    code = LANGS[lang][1]
    head_extra = ""
    if SITE_URL:
        head_extra += f'<link rel="canonical" href="{SITE_URL}{url_for(lang, slug)}">\n'
        for l2, (_, c2) in LANGS.items():
            head_extra += f'<link rel="alternate" hreflang="{c2}" href="{SITE_URL}{url_for(l2, slug)}">\n'
        head_extra += f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}{url_for("zh", slug)}">\n'
    if NOINDEX:
        head_extra += '<meta name="robots" content="noindex,nofollow">\n'
    ld = {
        "@context": "https://schema.org", "@type": "EducationalOrganization",
        "name": L("知日音乐 CHIMUSIC", "知日音楽 CHIMUSIC"), "alternateName": ["CHIMUSIC", "知日音楽", "知日音乐"],
        "description": desc, "slogan": "Beats never chill.",
        "parentOrganization": {"@type": "Organization", "name": L("知日塾（知日株式会社）", "知日塾（知日株式会社）")},
        "address": {"@type": "PostalAddress", "postalCode": "169-0075", "addressCountry": "JP", "addressRegion": "東京都",
                    "addressLocality": "新宿区", "streetAddress": "高田馬場2丁目13-12 進和ビル 1F-3F"},
        "telephone": ["+81-80-4340-9963", "400-0987-929"],
        "hasMap": "https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%96%B0%E5%AE%BF%E5%8C%BA%E9%AB%98%E7%94%B0%E9%A6%AC%E5%A0%B42%E4%B8%81%E7%9B%AE13-12",
    }
    ld["knowsAbout"] = [L("日本音乐留学", "日本の音楽留学"), L("日本音乐大学升学", "音楽大学受験"), L("音乐制作", "音楽制作"), L("作曲", "作曲"),
                        L("爵士与流行音乐", "ジャズ・ポップス"), L("音响设计", "音響デザイン"), L("艺术管理", "アートマネジメント"), L("音乐教育", "音楽教育")]
    ld["areaServed"] = ["JP", "CN"]
    ld["sameAs"] = ["https://www.xiaohongshu.com/user/profile/61e923fd000000002102aa6c"]
    if SITE_URL:
        ld["url"] = SITE_URL + url_for(lang, "")
        ld["@id"] = SITE_URL + url_for("zh", "") + "#org"
        ld["logo"] = f"{SITE_URL}{PREFIX}/static/img/og-3.jpg"
        ld["parentOrganization"]["url"] = SITE_URL + "/"
    lds = [ld]
    org_ref = {"@type": "EducationalOrganization", "name": ld["name"], **({"@id": ld["@id"]} if SITE_URL else {})}
    if slug == "":
        lds.append({"@context": "https://schema.org", "@type": "WebSite", "name": ld["name"], "alternateName": ["CHIMUSIC", "知日音乐", "知日音楽"],
                    "inLanguage": code, "publisher": org_ref, **({"url": SITE_URL + url_for(lang, "")} if SITE_URL else {})})
    if slug == "about":
        lds.append({"@context": "https://schema.org", "@type": "AboutPage", "name": title, "description": desc, "inLanguage": code,
                    "about": org_ref, "dateModified": pages.FACTS_UPDATED, **({"url": SITE_URL + url_for(lang, slug)} if SITE_URL else {})})
    if slug == "course":
        for cz, cj, dz, dj in [
                ("学部课程（日本音乐大学本科升学）", "学部コース（音楽大学 学部受験）", "面向报考日本音乐大学学部的留学生：音乐专业课、乐理和音乐史、视唱练耳、志望理由书、校内考实训、音乐日语和 EJU 日语。", "音楽大学の学部を受験する留学生向け：専門レッスン、楽典・音楽史、ソルフェージュ、志望理由書、入試対策、音楽日本語とEJU日本語。"),
                ("大学院课程（日本音乐大学修士升学）", "大学院コース（音楽大学 大学院受験）", "面向报考日本音乐大学大学院的留学生：音乐专业课、和声学和音乐研讨、研究计划书、校内考实训、音乐日语。", "音楽大学の大学院を受験する留学生向け：専門レッスン、和声学と音楽ゼミ、研究計画書、入試対策、音楽日本語。")]:
            lds.append({"@context": "https://schema.org", "@type": "Course", "name": L(cz, cj), "description": L(dz, dj), "inLanguage": ["zh", "ja"],
                        "provider": org_ref, **({"url": SITE_URL + url_for(lang, slug)} if SITE_URL else {})})
    if slug == "sessions" and SITE_URL:
        for k, tz, tj, dz, dj in pages.EVENTS:
            if k in pages.EVENT_VIDEOS:
                lds.append({"@context": "https://schema.org", "@type": "VideoObject", "name": L(tz + "的现场短片", tj + "の映像"),
                            "description": L(f"知日音乐{tz}的现场短片（无声）。{dz}", f"知日音楽「{tj}」の映像（音声なし）。{dj}"),
                            "thumbnailUrl": f"{SITE_URL}{PREFIX}/static/img/evv-{k}.webp", "contentUrl": f"{SITE_URL}{PREFIX}/static/video/ev-{k}.mp4",
                            "uploadDate": "2026-12-01", "publisher": org_ref})
    if SITE_URL and slug and "/" not in slug:
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": L("首页", "ホーム"), "item": SITE_URL + url_for(lang, "")},
            {"@type": "ListItem", "position": 2, "name": title.split("｜")[0]}]})
    if slug == "guide":
        lds.append({"@context": "https://schema.org", "@type": "ItemList", "name": title.split("｜")[0], "numberOfItems": len(stories.GUIDES), "itemListElement": [
            {"@type": "ListItem", "position": i, "name": L(*g["title"]), **({"url": SITE_URL + url_for(lang, "guide/" + g["slug"])} if SITE_URL else {})}
            for i, g in enumerate(sorted(stories.GUIDES, key=lambda g: g["date"], reverse=True), 1)]})
    if slug == "faq":
        lds.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": L(qz, qj), "acceptedAnswer": {"@type": "Answer", "text": L(az, aj)}}
            for qz, qj, az, aj in pages.FAQ]})
    st = {**{"stories/" + s["slug"]: s for s in stories.STORIES}, **{"guide/" + g["slug"]: g for g in stories.GUIDES}}.get(slug)
    if st:
        art = {"@context": "https://schema.org", "@type": "Article", "headline": L(*st["title"]), "description": desc,
               "datePublished": st["date"], "inLanguage": code,
               "author": {"@type": "Organization", "name": L("知日音乐 CHIMUSIC", "知日音楽 CHIMUSIC")},
               "publisher": {"@type": "Organization", "name": L("知日音乐 CHIMUSIC", "知日音楽 CHIMUSIC")}}
        if SITE_URL:
            art["mainEntityOfPage"] = SITE_URL + url_for(lang, slug)
            ph = st.get("photos")
            gp = pages.GUIDE_PHOTOS.get(st["slug"]) if slug.startswith("guide/") else None
            art["image"] = ([f"{SITE_URL}{PREFIX}/static/img/{f}.webp" for f, *_ in ph] if ph
                            else f"{SITE_URL}{PREFIX}/static/img/{gp[0]}.webp" if gp else f"{SITE_URL}{PREFIX}/static/img/og-3.jpg")
            lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": L("首页", "ホーム"), "item": SITE_URL + url_for(lang, "")},
                {"@type": "ListItem", "position": 2, "item": SITE_URL + url_for(lang, "guide" if slug.startswith("guide/") else "stories"),
                 "name": L("升学指南", "進学ガイド") if slug.startswith("guide/") else L("经验谈与指南", "体験記とガイド")},
                {"@type": "ListItem", "position": 3, "name": L(*st["title"])}]})
        lds.append(art)
    # 分享图：经验谈用学生本人的照片（<第一张照片去掉序号>-og.jpg），其余页面用通用图
    og_img = st["photos"][0][0].rsplit("-", 1)[0] + "-og.jpg" if st and st.get("photos") else "og-3.jpg"
    if SITE_URL:
        head_extra += (f'<meta property="og:url" content="{SITE_URL}{url_for(lang, slug)}">\n'
                       f'<meta property="og:image" content="{SITE_URL}{PREFIX}/static/img/{og_img}">\n'
                       '<meta name="twitter:card" content="summary_large_image">\n')
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in lds)

    if slug == "":
        # 站长平台的所有权验证标签（公开的验证码，删掉会失去验证）
        head_extra += '<meta name="google-site-verification" content="2JCfnUkkel_meZPlVgn7YEiCwSsahhXpa6Is2ePPcdw">\n'
        head_extra += (f'<link rel="preload" as="image" href="{u("static/img/live-hero3-m.webp", raw=True)}" media="(max-width:760px)" fetchpriority="high">\n'
                       f'<link rel="preload" as="image" href="{u("static/img/live-hero3.webp", raw=True)}" imagesrcset="{u("static/img/live-hero3-800.webp", raw=True)} 800w, {u("static/img/live-hero3.webp", raw=True)} 1600w" imagesizes="100vw" media="(min-width:761px)" fetchpriority="high">\n')
        top = f'''<section class="hero">
<picture><source media="(max-width:760px)" srcset="{u("static/img/live-hero3-m.webp", raw=True)}" width="640" height="1080"><img src="{u("static/img/live-hero3.webp", raw=True)}" srcset="{u("static/img/live-hero3-800.webp", raw=True)} 800w, {u("static/img/live-hero3.webp", raw=True)} 1600w" sizes="100vw" width="1600" height="900" fetchpriority="high" alt="{L("live house 舞台上的乐队演出：萨克斯、键盘、贝斯和鼓", "ライブハウスのステージで演奏するバンド：サックス、キーボード、ベース、ドラム")}"></picture>
<video class="hv" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" data-src="{u("static/video/hero.mp4", raw=True)}" data-src-m="{u("static/video/hero-m.mp4", raw=True)}"></video>
{header(L, u, lang, slug, nav, False)}
<div class="hero-in"><p class="d" lang="en">Beats<br>never chill.</p>
<div class="hero-row"><h1>{L("流行音乐、音乐制作、作曲。面向留学生的日本音乐大学升学塾，在东京高田马场。", "ポップス、音楽制作、作曲。留学生のための音楽大学受験塾。東京・高田馬場。")}</h1>
<a class="btn" href="{u("contact")}{FORM_ANCHOR}">{L("预约免费评估 →", "無料診断を予約 →")}</a></div></div>
</section>'''
    else:
        h1 = title.split("｜")[0]
        # 经验谈内页的页头用它封面的颜色和编号
        cat = next((i for i, x in enumerate(stories.STORIES, 1) if "stories/" + x["slug"] == slug), 0)
        ph_cls = f' cv c{(cat - 1) % 4 + 1}' if cat else ""
        cat_no = f'<p class="cat" aria-hidden="true">CHI-{cat:03d}</p>' if cat else ""
        bc = ""
        if slug.startswith(("stories/", "guide/")):
            up, upn = ("guide", L("升学指南", "進学ガイド")) if slug.startswith("guide/") else ("stories", L("经验谈与指南", "体験記とガイド"))
            bc = (f'<nav class="bc" aria-label="{L("当前位置", "パンくずリスト")}"><a href="{u("")}">{L("首页", "ホーム")}</a><span aria-hidden="true">/</span>'
                  f'<a href="{u(up)}">{upn}</a></nav>')
        top = f'''{header(L, u, lang, slug, nav, True)}
<div class="ph{ph_cls}"><div class="wrap">{bc}{cat_no}<p class="d" lang="en">{en}</p><h1>{h1}</h1><p>{desc}</p></div></div>'''

    foot_links = "".join(f'<a href="{u(s)}">{name}</a>' for s, name in nav if s)
    return f'''<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{meta_desc(desc)}">
<meta name="theme-color" content="#0b0b0b">
<meta property="og:type" content="{"article" if slug.startswith(("stories/", "guide/")) else "website"}">
<meta property="og:site_name" content="{L("知日音乐 CHIMUSIC", "知日音楽 CHIMUSIC")}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{meta_desc(desc)}">
<meta property="og:locale" content="{code.replace("-", "_")}">
{head_extra}<link rel="preload" href="{PREFIX}/static/fonts/archivo-cond-900.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{PREFIX}/static/site.css?v={css_v}">
<link rel="icon" href="{PREFIX}/static/favicon.svg" type="image/svg+xml">
{ld_html}</head>
<body>
<a class="skip" href="#main">{L("跳到正文", "本文へスキップ")}</a>
{top}
<main id="main">{body}</main>
<section class="cta-b"><div class="wrap">
<h2>{L("下一个 OFFER<br>属于你。", "次の合格は、<br>あなたの番。")}</h2>
{qr_block(L, lang, slug)}
<div class="tel">{form_link(L, u, slug)}<a class="btn k2" href="tel:4000987929">{L("中国热线 400 0987 929", "中国 400 0987 929")}</a><a class="btn o" href="tel:+818043409963">{L("日本热线 080 4340 9963", "日本 080 4340 9963")}</a></div>
</div></section>
<footer class="ft"><div class="wrap">
<div><b>CHIMUSIC {L("知日音乐", "知日音楽")}</b><p>{L("知日塾（知日株式会社）旗下 · 面向留学生的音乐教育品牌", "知日塾（知日株式会社）運営・留学生のための音楽教育ブランド")}</p>
<p>〒169-0075 東京都新宿区高田馬場2丁目13-12 進和ビル 1F–3F</p></div>
<nav aria-label="{L("页脚导航", "フッターナビゲーション")}">{foot_links}<a href="{url_for("ja" if lang == "zh" else "zh", slug)}">{L("日本語", "中文")}</a></nav>
</div></footer>
<script src="{PREFIX}/static/site.js?v={JS_V}" defer></script>
</body>
</html>
'''


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT / "static")
    css_v = hashlib.md5((ROOT / "static/site.css").read_bytes()).hexdigest()[:8]
    built = {}
    for lang in LANGS:
        L, u = make_helpers(lang)
        plist = pages.all_pages(L, u)
        nav = [(s, n) for s, n, *_ in plist if n]  # 没有导航名的页面（经验谈、指南的内页）不进导航
        for slug, _name, en, title, desc, body in plist:
            html = render(lang, slug, nav, en, title, desc, body, css_v)
            d = OUT / LANGS[lang][0].strip("/") / slug
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(html, encoding="utf-8")
            built[(lang, slug)] = html

    robots = "User-agent: *\n" + ("Disallow: /\n" if NOINDEX else "Allow: /\n")
    if SITE_URL:
        today = date.today().isoformat()
        urls = "".join(f"<url><loc>{SITE_URL}{url_for(l, s)}</loc><lastmod>{today}</lastmod></url>\n" for (l, s) in built)
        (OUT / "sitemap.xml").write_text(
            f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
        robots += f"Sitemap: {SITE_URL}{PREFIX}/sitemap.xml\n"
    # llms.txt：给 AI 搜索看的站点说明（事实和页面清单）。挂在子目录下时，主站的 llms.txt 需要链到这里。
    if SITE_URL:
        Lz, uz = make_helpers("zh")
        pl = pages.all_pages(Lz, uz)
        def line(slug, title, desc):
            return f"- [{title}]({SITE_URL}{url_for('zh', slug)})：{desc}"
        main = [line(s, t_, d) for s, n, _e, t_, d, _b in pl if "/" not in s]
        st_ = [line(s, t_, d) for s, n, _e, t_, d, _b in pl if s.startswith("stories/")]
        gd = [line(s, t_, d) for s, n, _e, t_, d, _b in pl if s.startswith("guide/")]
        schools = "、".join(f"{z} {n}" for z, _, n in pages.SCHOOLS_TOTAL)
        partners = "；".join(f"{nz}（{tz}）" for _, nz, _, tz, *_ in pages.PARTNERS)
        llms = f"""# 知日音乐 CHIMUSIC

> 知日音乐（CHIMUSIC，日文「知日音楽」）是知日塾（知日株式会社）旗下面向留学生的日本音乐大学升学塾，本部在东京高田马场，辅导日本音乐大学学部和大学院的报考，以流行音乐、音乐制作、作曲为主。

## 关键事实（更新于 {pages.FACTS_UPDATED}）

- 运营：知日塾（知日株式会社）。官网 {SITE_URL}{url_for('zh', '')}，日文版 {SITE_URL}{url_for('ja', '')}
- 本部：日本东京都新宿区高田马场 2-13-12 进和大楼 1F–3F（〒169-0075）。另有大阪、京都和中国的成都、西安、武汉、上海、广州校区
- 电话：日本 080 4340 9963；中国 400 0987 929
- 方向：音乐制作、作曲、爵士流行、音响设计、声乐与音乐剧、艺术管理、音乐教育
- 课程：学部课程、大学院课程（音乐专业课、理论课、校内考实训、音乐日语；VIP 一对一或小班）
- 合格：2021—2026 年累计 341 人次（不完全统计）；2026 年度 110 份，2025 年度 108 份，2024 年度 83 份；2024、2025 年度合格率 95%
- 主要合格院校（2021—2026 年累计人次）：{schools}
- 老师：{len(pages.STAFF) + len(pages.TEACHERS)} 位（知日音乐自己的老师，和音乐大学的老师、一线音乐人）
- 和音乐大学的合作：{partners}。记录和原文见 {SITE_URL}{url_for('zh', '')}#partners
- 官方账号：微信公众号「知日音楽CHIMUSIC」；小红书「知日音乐-日本音乐留学」

## 主要页面

{chr(10).join(main)}

## 合格经验谈

{chr(10).join(st_)}

## 升学指南

{chr(10).join(gd)}

## 说明

- 合格数字按合格通知的份数或人次统计，一人合格多所学校时分别计算。
- 每个页面都有日文版，把网址里的 {PREFIX}/ 换成 {PREFIX}/ja/ 即可。
"""
        (OUT / "llms.txt").write_text(llms, encoding="utf-8")
        # IndexNow 的密钥文件（公开的，用来向必应等搜索引擎提交网址）
        (OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    if not PREFIX:  # 挂在子目录下时 robots.txt 不生效，由主站的 robots.txt 负责
        (OUT / "robots.txt").write_text(robots, encoding="utf-8")
    # IIS 主机（www.chinichi.com）用：默认文档、webp / woff2 的类型。其他主机会忽略这个文件。
    cfg = WEB_CONFIG.replace("__PREFIX__", PREFIX)
    if os.environ.get("NO_CUSTOM_404") == "1":  # 主机不允许子目录改错误页时的退路
        cfg = re.sub(r"    <httpErrors.*?</httpErrors>\n", "", cfg, flags=re.S)
    (OUT / "web.config").write_text(cfg, encoding="utf-8")
    # 找不到页面时显示的页面（不进站点地图，禁止收录）
    L, u = make_helpers("zh")
    body404 = f'''<section class="sec"><div class="wrap"><p class="lead" lang="ja">お探しのページは見つかりませんでした。</p>
<p style="margin-top:28px;display:flex;flex-wrap:wrap;gap:12px"><a class="btn" href="{u("")}">回到首页</a><a class="btn o" href="{url_for("ja", "")}" lang="ja">日本語トップへ</a></p></div></section>'''
    nav_zh = [(s, n) for s, n, *_ in pages.all_pages(L, u) if n]
    html404 = render("zh", "404", nav_zh, "404", "找不到页面｜知日音乐 CHIMUSIC", "这个网址没有内容，可能是链接写错了或页面已经移走。请从首页重新进入。", body404, css_v)
    html404 = re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n', "", html404).replace("<meta name=\"theme-color\"", "<meta name=\"robots\" content=\"noindex\">\n<meta name=\"theme-color\"")
    # 没有日文版的 404 页：页头页脚的「日本語」改指日文首页，不然会再跳一次 404
    html404 = html404.replace(f'href="{url_for("ja", "404")}"', f'href="{url_for("ja", "")}"')
    html404 = re.sub(r'<meta property="og:url"[^>]*>\n', "", html404)
    assert "/404/" not in html404, "404 页里还有指向 /404/ 的链接"
    (OUT / "404.html").write_text(html404, encoding="utf-8")

    # ---- 检查 ----
    errors = []
    # 合格经验谈每篇都要有照片（2026-12-02 定的规矩：纯文字看着太干）
    for s in stories.STORIES:
        if not s.get("photos"):
            errors.append(f"经验谈 {s['slug']} 没有照片：在 photos 里放 1 到 3 张学生本人的照片")
        if s.get("photos"):  # 卡片缩略图和分享图
            f0 = s["photos"][0][0]
            for extra in (f0 + "-480.webp", f0.rsplit("-", 1)[0] + "-og.jpg"):
                if not os.path.exists(os.path.join(ROOT, "static", "img", extra)):
                    errors.append(f"经验谈 {s['slug']} 缺 static/img/{extra}（卡片缩略图 480 宽 webp、分享图 1200×630 jpg）")
        for f, *_ in s.get("photos", []):
            if not (ROOT / "static/img" / (f + ".webp")).exists():
                errors.append(f"经验谈 {s['slug']} 的照片文件不存在：{f}.webp")
    zh = {s for (l, s) in built if l == "zh"}
    ja = {s for (l, s) in built if l == "ja"}
    if zh != ja:
        errors.append(f"中日页面不成对：{zh ^ ja}")
    for (lang, slug), html in built.items():
        for href in re.findall(r'(?:href|src)="([^"#]+)"', html):
            if href.startswith(("http", "tel:", "mailto:")):
                continue
            p = href[len(PREFIX):].split("?")[0]
            target = OUT / p.lstrip("/")
            if p.endswith("/"):
                target = target / "index.html"
            if not target.exists():
                errors.append(f"{lang}/{slug}: 链接不存在 {href}")
        if len(re.findall(r"<h1[ >]", html)) != 1:
            errors.append(f"{lang}/{slug}: h1 数量不是 1")
        if lang == "zh" and re.search(r"[ぁ-んァ-ヶー]{14,}", re.sub(r'lang="ja".*?</a>', "", html)):
            errors.append(f"zh/{slug}: 中文页里混入了成段日文")
    titles = {}
    for (lang, slug), html in built.items():
        t = re.search(r"<title>(.*?)</title>", html).group(1)
        if (lang, t) in titles:
            errors.append(f"{lang}/{slug}: 标题和 {titles[(lang, t)]} 重复")
        titles[(lang, t)] = slug
        if not re.search(r'<meta name="description" content="[^"]{20,}"', html):
            errors.append(f"{lang}/{slug}: 缺少页面描述")
        for alt in re.findall(r'<img [^>]*?alt="([^"]*)"', html):
            if not alt.strip():
                errors.append(f"{lang}/{slug}: 有图片没有文字说明")
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print(f"OK：{len(built)} 个页面 → {OUT}" + ("" if SITE_URL else "（未设 SITE_URL，没有写 canonical / hreflang / sitemap）"))


if __name__ == "__main__":
    main()
