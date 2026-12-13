#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 manuals/README.md：目录索引 + 抓取规范 + 统计（数字取自各站点清单）。"""
import os
import re

ROOT = "/data2/Single-cell-Omics-Skill/manuals"
SITE_DESC = {
    "seurat": ("Seurat v6 官方文档（satijalab.org）", "R / Seurat"),
    "sc-best-practices": ("Single-cell Best Practices（Theis 组教科书，sc-best-practices.org）",
                          "Python + R 双语最佳实践"),
    "scanpy": ("Scanpy 官方文档（scanpy.scverse.org/en/stable）", "Python / scanpy"),
    "anndata": ("AnnData 官方文档（anndata.scverse.org/en/stable）", "Python / anndata"),
    "scvi-tools": ("scvi-tools 官方文档（docs.scvi-tools.org/en/stable）", "Python / 深度生成模型"),
}
SITE_SRC = {
    "seurat": "https://satijalab.org/seurat/",
    "sc-best-practices": "https://www.sc-best-practices.org/sitemap.xml",
    "scanpy": "https://scanpy.scverse.org/en/stable/searchindex.js",
    "anndata": "https://anndata.scverse.org/en/stable/searchindex.js",
    "scvi-tools": "https://docs.scvi-tools.org/en/stable/searchindex.js",
}


def stats(site):
    d = os.path.join(ROOT, site)
    if not os.path.isdir(d):
        return None
    files = [f for f in os.listdir(d) if re.match(r"^\d{3}_.*\.md$", f)]
    mb = sum(os.path.getsize(os.path.join(d, f)) for f in files) / 1024 ** 2
    nums = sorted(int(f[:3]) for f in files)
    return {"n": len(files), "mb": mb, "max": max(nums) if nums else 0,
            "gaps": [n for n in range(1, (max(nums) if nums else 0) + 1) if n not in nums]}


def main():
    sites = [s for s in ("seurat", "sc-best-practices", "scanpy", "anndata", "scvi-tools")
             if os.path.isdir(os.path.join(ROOT, s))]
    L = ["# manuals · 单细胞文档库", "",
         "把单细胞生态的官方文档整站转成**编号 markdown**，便于检索、diff 和喂给模型。", "",
         "## 目录", "",
         "| 文件夹 | 内容 | 语言/生态 | 文件数 | 体积 | 缺号 |",
         "|---|---|---|---|---|---|"]
    tot = 0
    for s in sites:
        st = stats(s)
        if not st:
            continue
        tot += st["n"]
        desc, eco = SITE_DESC.get(s, (s, ""))
        gap = "无" if not st["gaps"] else f"{len(st['gaps'])} 个（{st['gaps'][0]}–{st['gaps'][-1]}）"
        L.append(f"| `{s}/` | {desc} | {eco} | {st['n']} | {st['mb']:.1f} MB | {gap} |")
    L += ["", f"合计 **{tot}** 篇 markdown。", "",
          "## 文件规范", "",
          "```",
          "<site>/",
          "├── 001_<slug>.md      正文，首行 # 标题，第二行 > Source: <原文 URL>",
          "├── 002_<slug>.md",
          "├── ...",
          "├── _MANIFEST.tsv       num / slug / url / bytes / method",
          "├── _SITEMAP.tsv        num / slug / url（抓取顺序）",
          "├── _sitemap.xml        站点原始 sitemap（可获取时）",
          "├── _searchindex.js     （scanpy / anndata）Sphinx 文档索引，页码来源",
          "└── _INDEX.md           带链接的可点击目录",
          "```", "",
          "编号 = 阅读顺序：索引页 → 教程 → 指南 → API 参考（scanpy/anndata 按此排序）。",
          "", "## 覆盖基准", "",
          "- **seurat**：官方 sitemap.xml（304 条），排除 4 个非文档页"
          "（404 / LICENSE / LICENSE-text / CODE_OF_CONDUCT）→ 300。",
          "- **sc-best-practices**：官方 sitemap.xml 全部 53 条。",
          "- **scanpy**：`searchindex.js` 的 `docnames` 全部 310 条（Sphinx 全量文档）。",
          "- **anndata**：`searchindex.js` 的 `docnames` 全部 193 条。",
          "", "## 抓取规则", "",
          "- 取页面正文容器（`article` / `main` / `div[role=main]`），去掉导航、侧栏、页脚、"
          "「编辑本页」等装饰节点；",
          "- 相对链接一律转绝对 URL，图片保留外链（不下载二进制）；",
          "- 用 `pandoc -f html -t gfm --wrap=none` 转 markdown，代码块保留原语言标记；",
          "- 幂等：重跑只补缺失页，`--force` 才重抓。", "",
          "## 重新抓取", "",
          "```bash",
          "cd /data2/Single-cell-Omics-Skill/tools",
          "python3 fetch_web_docs.py all              # 补缺失（已有文件跳过）",
          "python3 fetch_web_docs.py scanpy --force   # 强制重抓某站",
          "python3 verify_manuals.py                  # 体检：编号/清单/空文件/残留 HTML",
          "python3 make_new_readme.py                 # 重新生成本 README",
          "```", "",
          "## 社区工具目录（原文全量）", "",
          "| 目录/文件 | 内容 |",
          "|---|---|",
          "| `seandavi_awesome-single-cell_README.md` | 跨任务工具/教程/数据库总目录 |",
          "| `scRNA-seq/mdozmorov_scRNA-seq_notes_README.md` | scRNA-seq 工具与论文（按阶段） |",
          "| `scRNA-seq/crazyhottommy_scRNAseq-analysis-notes_README.md` | 实操笔记与坑 |",
          "| `scATAC-seq/mdozmorov_scATAC-seq_notes_README.md` | ATAC 预处理/插补/多组学 |",
          "| `scHiC/mdozmorov_scHiC_notes_README.md` | scHi-C 归一化/聚类/结构 |",
          "| `spatial_omics/crazyhottommy_awesome_spatial_omics_README.md` | 空间组学方法与基准 |",
          "", "工具选择速查见 `appendix/a04_tool_catalog.md`（skill 根目录）。", "",
          "## 各站入口", ""]
    for s in sites:
        L.append(f"- **{s}**：{SITE_SRC.get(s, '')}")
    L += ["", "## 已知问题", ""]
    gaps = [(s, stats(s)["gaps"]) for s in sites if stats(s) and stats(s)["gaps"]]
    for s, g in gaps:
        L.append(f"- `{s}/` 缺号 {len(g)} 个：{g[:10]}"
                 f"{' …' if len(g) > 10 else ''}（重跑 `fetch_web_docs.py {s}` 可补）")
    L += [
        "- 图片未下载：正文中的图仍是外链 URL（`![](https://…)`），离线时不可见。",
        "- scverse 两站有 Cloudflare 管理挑战，直接 `curl` 会 429；补抓用 `mdcli`"
        "（可过挑战），失败时回退 Wayback Machine。",
        "- notebook 输出中的复杂表格已压平成 GFM 表格（单元格内列表以 `;` 连接），"
        "交互式 widget / 动画不会保留。",
        "- 页面清单来自各站 sitemap / `searchindex.js`，站点若有不进索引的隐藏页不会被收录。",
        "- seurat 的 4 个非文档页（404 / LICENSE / CODE_OF_CONDUCT）有意不收录。",
    ]
    if not gaps:
        L.insert(-5, "- 编号连续性：全部站点无缺号。")
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf8").write("\n".join(L) + "\n")
    print("-> manuals/README.md")


if __name__ == "__main__":
    main()
