#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把在线文档站整站抓成编号 markdown，格式与 manuals/seurat 保持一致。

每个站点输出一个文件夹：
  _sitemap.xml      原始 sitemap
  _SITEMAP.tsv      num / slug / url（抓取顺序）
  _MANIFEST.tsv     num / slug / url / bytes / method
  NNN_<slug>.md     正文，首行 # 标题，第二行 > Source: <url>

用法:
  python fetch_web_docs.py sc-best-practices
  python fetch_web_docs.py scanpy anndata
  python fetch_web_docs.py all --force
"""
import argparse
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
import urllib.parse
import urllib.error
import urllib.request

from bs4 import BeautifulSoup

ROOT = "/data2/Single-cell-Omics-Skill/manuals"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
SLEEP = 0.6
WORKERS = 1

SITES = {
    "sc-best-practices": {
        "base": "https://www.sc-best-practices.org",
        "sitemap": "https://www.sc-best-practices.org/sitemap.xml",
        "mode": "sitemap",
    },
    "scanpy": {
        "base": "https://scanpy.scverse.org/en/stable",
        "sitemap": "https://scanpy.scverse.org/sitemap.xml",
        "mode": "searchindex",
        "searchindex": "https://scanpy.scverse.org/en/stable/searchindex.js",
    },
    "anndata": {
        "base": "https://anndata.scverse.org/en/stable",
        "sitemap": "https://anndata.scverse.org/sitemap.xml",
        "mode": "searchindex",
        "searchindex": "https://anndata.scverse.org/en/stable/searchindex.js",
    },
    "scvi-tools": {
        "base": "https://docs.scvi-tools.org/en/stable",
        "sitemap": "https://docs.scvi-tools.org/sitemap.xml",
        "mode": "searchindex",
        "searchindex": "https://docs.scvi-tools.org/en/stable/searchindex.js",
    },
}

MAIN_SELECTORS = ["article.bd-article", "main#main-content", "main",
                  "div[role='main']", "div.document", "div.body", "article"]


def fetch(url, retries=6, timeout=40):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            last = e
            time.sleep(90.0 * (i + 1) if e.code == 429 else 2.0 * (i + 1))
        except Exception as e:              # noqa: BLE001
            last = e
            time.sleep(1.0 * (i + 1))
    raise last


def text_of(b):
    return b.decode("utf-8", "ignore")


def mdcli(url):
    """Fallback for Cloudflare-protected pages (scverse docs): mdcli can pass
    the managed challenge where plain urllib gets 429."""
    try:
        p = subprocess.run(["mdcli", url], capture_output=True, text=True, timeout=150)
        return p.stdout or ""
    except Exception:                       # noqa: BLE001
        return ""


def slugify(path):
    s = re.sub(r"\.html?$", "", path)
    s = s.strip("/").replace("/", "_")
    s = re.sub(r"[^0-9A-Za-z._-]+", "-", s)
    s = re.sub(r"-{2,}", "-", s).strip("-.")
    return s or "index"


def collect_urls(cfg):
    """返回 [(url, slug)]，按阅读顺序。"""
    os.makedirs(os.path.join(ROOT, cfg["name"]), exist_ok=True)
    sm_path = os.path.join(ROOT, cfg["name"], "_sitemap.xml")
    if os.path.exists(sm_path) and os.path.getsize(sm_path) > 50:
        raw = open(sm_path, "rb").read()          # 已缓存，避免重复请求
    else:
        raw = fetch(cfg["sitemap"])
        open(sm_path, "wb").write(raw)
    locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", text_of(raw))

    if cfg["mode"] == "sitemap":
        base = cfg["base"]
        urls = []
        for u in locs:
            p = urllib.parse.urlparse(u)
            fixed = urllib.parse.urlunparse(p._replace(scheme="https",
                                                       netloc=urllib.parse.urlparse(base).netloc))
            urls.append(fixed.rstrip("/") or base + "/")
        # 去重保序
        seen, out = set(), []
        for u in urls:
            if u not in seen:
                seen.add(u)
                out.append(u)
        return [(u, "index" if u.rstrip("/") == cfg["base"].rstrip("/")
                 else slugify(urllib.parse.urlparse(u).path)) for u in out]

    # searchindex 模式
    si_path = os.path.join(ROOT, cfg["name"], "_searchindex.js")
    if os.path.exists(si_path) and os.path.getsize(si_path) > 1000:
        si = open(si_path, "rb").read()
    else:
        si = fetch(cfg["searchindex"])
        open(si_path, "wb").write(si)
    m = re.search(r'"docnames":\s*\[(.*?)\]', text_of(si), re.S)
    docs = re.findall(r'"([^"]+)"', m.group(1)) if m else []
    if not docs:
        raise SystemExit(f"{cfg['name']}: searchindex 里没找到 docnames")

    def key(d):
        if d == "index":
            return (0, d)
        if "/" not in d:
            return (1, d)
        top = d.split("/")[0]
        if top in ("tutorials", "notebooks", "getting-started", "basic", "concatenation",
                   "sparse", "experimental", "tutorial", "how-to", "benchmarking"):
            return (2, d)
        if top == "api":
            return (4, d)
        return (3, d)
    docs.sort(key=key)
    return [(f"{cfg['base']}/{d}.html", slugify(d)) for d in docs]


def extract_main(html, url):
    soup = BeautifulSoup(html, "lxml")
    for sel in MAIN_SELECTORS:
        node = soup.select_one(sel)
        if node and len(node.get_text(strip=True)) > 120:
            break
    else:
        node = soup.body or soup
    # 去掉导航/脚本/装饰性噪音
    for sel in ("nav", "script", "style", "footer", "form", "button", "svg",
                "div.bd-sidebar", "div.bd-toc", "div.sphinxsidebar", "a.headerlink",
                "div.prev-next-area", "div.related", "div#searchbox",
                ".myst-fm-block", ".myst-fm-badges", ".headerlink",
                ".bd-content-title", ".only-html", ".announcement",
                "div.hidden", "div[class*='sticky']"):
        for t in node.select(sel):
            t.decompose()
    # 把无语义的容器摊平成纯标签，避免 markdown 里塞满 <div>
    for _ in range(3):
        for t in node.find_all(["div", "span", "section", "font", "center"]):
            t.unwrap()
    # 空标题、空段落、空链接（装饰性卡片）
    for t in node.find_all(["p", "h1", "h2", "h3", "h4", "h5", "h6"]):
        if not t.get_text(strip=True) and not t.find(["img", "table", "pre"]):
            t.decompose()
    for t in node.find_all("a"):
        if not t.get_text(strip=True) and not t.find("img"):
            t.decompose()
    # 相对链接转绝对
    for tag in node.find_all(["a", "img"]):
        for attr in ("href", "src"):
            v = tag.get(attr)
            if v and not v.startswith(("http", "#", "mailto:", "data:")):
                tag[attr] = urllib.parse.urljoin(url, v)
    # 去掉 a/img 上的样式属性，否则 pandoc 会原样输出 HTML 而不转成 markdown 链接
    for a in node.find_all("a"):
        for k in list(a.attrs):
            if k not in ("href", "title"):
                del a[k]
    for im in node.find_all("img"):
        for k in list(im.attrs):
            if k not in ("src", "alt", "title", "width", "height"):
                del im[k]
    for fg in node.find_all("figure"):
        fg.unwrap()
    # 表格/代码块上的 class 会让 pandoc 放弃转换，去掉
    for tg in node.find_all(["table", "thead", "tbody", "tr", "th", "td", "pre"]):
        for k in list(tg.attrs):
            del tg[k]
    # 只返回内部 HTML，避免容器自身的 <div role="main"> 被原样输出
    return "".join(str(c) for c in node.contents)


def html_to_md(fragment):
    p = subprocess.run(["pandoc", "-f", "html", "-t", "gfm", "--wrap=none"],
                       input=fragment.encode("utf8"), capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.decode("utf8", "ignore")[:300])
    md = p.stdout.decode("utf8", "ignore")
    # 清掉残留的空锚点与无语义容器标签
    md = re.sub(r"<a\b[^>]*>\s*</a>", "", md)
    md = re.sub(r"</?div\b[^>]*>", "", md)
    md = re.sub(r"</?span\b[^>]*>", "", md)
    md = re.sub(r"</?section\b[^>]*>", "", md)
    md = re.sub(r"\[\]\([^)]*\)", "", md)          # 空链接
    md = re.sub(r"\[\s*\]\([^)]*\)", "", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    md = "\n".join(l for l in md.split("\n") if l.strip() or True)
    md = re.sub(r"\n{3,}", "\n\n", md).strip()
    return md


def title_of(page_html, url):
    """优先页面 h1，其次 <title>（去掉站点后缀）。"""
    soup = BeautifulSoup(page_html, "lxml")
    h1 = soup.find("h1")
    if h1:
        t = re.sub(r"\s+", " ", h1.get_text(strip=True)).strip()
        t = re.sub(r"[#¶\s]+$", "", t)
        if t:
            return t
    t = soup.find("title")
    if t and t.get_text(strip=True):
        s = re.sub(r"\s+", " ", t.get_text(strip=True)).strip()
        s = re.split(r"\s+[—|–]\s+|\s+-\s+", s)[0]
        return s.strip()
    return slugify(urllib.parse.urlparse(url).path)


def run(name, force=False):
    cfg = dict(SITES[name], name=name)
    out = os.path.join(ROOT, cfg["name"])
    os.makedirs(out, exist_ok=True)
    print(f"\n=== {name} ===")
    items = collect_urls(cfg)
    print(f"  待抓 {len(items)} 页")

    rows = [None] * len(items)
    n_new = n_skip = n_fail = 0

    def work(i, url, slug):
        fn = os.path.join(out, f"{i:03d}_{slug}.md")
        if os.path.exists(fn) and not force and os.path.getsize(fn) > 200:
            return i, "skip", os.path.getsize(fn), None
        try:
            html = text_of(fetch(url))
            frag = extract_main(html, url)
            md = html_to_md(frag)
            if len(md) < 60:
                raise RuntimeError("内容过短")
            title = title_of(html, url)
        except Exception:                   # noqa: BLE001  ← Cloudflare 429 etc.
            md_raw = mdcli(url)
            if len(md_raw.strip()) < 60:
                raise
            lines = md_raw.split("\n")
            title = (lines[0][2:].strip() if lines and lines[0].startswith("# ")
                     else slug)
            title = (lines[0][2:].strip() if lines and lines[0].startswith("# ")
                     else slug)
            md = "\n".join(lines[1:]).lstrip()
            md = re.sub(r"\[#\]\([^)]*\)|\[¶\]\([^)]*\)", "", md)
            md = re.sub(r"\n{3,}", "\n\n", md).strip()
        md_lines = md.split("\n")
        if md_lines and md_lines[0].lstrip("# ").strip() == title.strip():
            md = "\n".join(md_lines[1:]).lstrip()
        body = f"# {title}\n\n> Source: {url}\n\n{md}\n"
        open(fn, "w", encoding="utf8").write(body)
        return i, "new", len(body.encode("utf8")), None

    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = [ex.submit(work, i, u, sl) for i, (u, sl) in enumerate(items, 1)]
        done = 0
        for f in as_completed(futs):
            done += 1
            try:
                i, kind, size, _ = f.result()
                slug, url = items[i - 1][1], items[i - 1][0]
                rows[i - 1] = (i, slug, url, size)
                if kind == "new":
                    n_new += 1
                else:
                    n_skip += 1
            except Exception as e:          # noqa: BLE001
                n_fail += 1
                print(f"    ✗ {e}")
            if done % 20 == 0:
                print(f"    {done}/{len(items)} ...")
            time.sleep(SLEEP / WORKERS)

    sitemap_rows = ["num\tslug\turl"]
    manifest_rows = ["num\tslug\turl\tbytes\tmethod"]
    for i, (u, sl) in enumerate(items, 1):
        sitemap_rows.append(f"{i}\t{sl}\t{u}")
        fn = os.path.join(out, f"{i:03d}_{sl}.md")
        if os.path.exists(fn):
            manifest_rows.append(f"{i}\t{sl}\t{u}\t{os.path.getsize(fn)}\tpandoc")

    open(os.path.join(out, "_SITEMAP.tsv"), "w", encoding="utf8").write("\n".join(sitemap_rows) + "\n")
    open(os.path.join(out, "_MANIFEST.tsv"), "w", encoding="utf8").write("\n".join(manifest_rows) + "\n")
    print(f"  完成：新增 {n_new} / 跳过 {n_skip} / 失败 {n_fail} → {out}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sites", nargs="+", help="sc-best-practices | scanpy | anndata | all")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    targets = list(SITES) if "all" in a.sites else a.sites
    for t in targets:
        if t not in SITES:
            print(f"未知站点 {t}", file=sys.stderr)
            continue
        run(t, a.force)


if __name__ == "__main__":
    main()
