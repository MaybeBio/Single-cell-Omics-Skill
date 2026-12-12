#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""体检 manuals/ 下每个文档文件夹：编号连续性、清单一致性、空文件、残留 HTML。

用法:
  python verify_manuals.py            # 检查全部
  python verify_manuals.py scanpy
"""
import os
import re
import sys

ROOT = "/data2/Single-cell-Omics-Skill/manuals"


def check(site):
    d = os.path.join(ROOT, site)
    if not os.path.isdir(d):
        return None
    files = sorted(f for f in os.listdir(d) if re.match(r"^\d{3}_.*\.md$", f))
    if not files:                      # e.g. community catalogs, not numbered mirrors
        return None
    nums = [int(f[:3]) for f in files]
    gaps = [n for n in range(1, (max(nums) if nums else 0) + 1) if n not in nums]
    empty = [f for f in files if os.path.getsize(os.path.join(d, f)) < 120]
    no_src = [f for f in files
              if "> Source:" not in open(os.path.join(d, f), encoding="utf8").read(400)]
    html = []
    for f in files:
        txt = open(os.path.join(d, f), encoding="utf8").read()
        n = len(re.findall(r"<(div|span|a|section)\b", txt))
        if n > 3:
            html.append((f, n))
    man = os.path.join(d, "_MANIFEST.tsv")
    rows = 0
    if os.path.exists(man):
        rows = max(0, len(open(man, encoding="utf8").read().splitlines()) - 1)
    total = sum(os.path.getsize(os.path.join(d, f)) for f in files)
    return {
        "site": site, "files": len(files), "manifest": rows,
        "max_num": max(nums) if nums else 0, "gaps": gaps,
        "empty": empty, "no_source": no_src, "html_heavy": html,
        "mb": total / 1024 ** 2,
        "sitemap": os.path.exists(os.path.join(d, "_sitemap.xml")),
        "sitemap_tsv": os.path.exists(os.path.join(d, "_SITEMAP.tsv")),
    }


def main():
    sites = sys.argv[1:] or sorted(x for x in os.listdir(ROOT)
                                   if os.path.isdir(os.path.join(ROOT, x)))
    print(f"{'站点':<20}{'md':>6}{'清单':>6}{'最大编号':>9}{'体积MB':>9}  sitemap  问题")
    print("-" * 78)
    bad = 0
    for s in sites:
        r = check(s)
        if not r:
            continue
        probs = []
        if r["files"] != r["manifest"]:
            probs.append(f"清单{ r['manifest']}≠文件{r['files']}")
        if r["gaps"]:
            probs.append(f"缺号{r['gaps'][:5]}")
        if r["empty"]:
            probs.append(f"空文件{len(r['empty'])}")
        if r["no_source"]:
            probs.append(f"无Source{len(r['no_source'])}")
        if r["html_heavy"]:
            probs.append(f"HTML残留{len(r['html_heavy'])}")
        if not r["sitemap"]:
            probs.append("无_sitemap.xml")
        bad += len(probs)
        print(f"{s:<20}{r['files']:>6}{r['manifest']:>6}{r['max_num']:>9}"
              f"{r['mb']:>9.1f}  {'✓' if r['sitemap'] else '✗':^8}  "
              f"{'；'.join(probs) if probs else 'OK'}")
    print(f"\n合计问题: {bad}")


if __name__ == "__main__":
    main()
