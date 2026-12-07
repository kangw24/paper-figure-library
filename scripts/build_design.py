"""Browse paper figures by visual design, including examples from other categories."""
from html import escape


THEMES = {
    "构图与视觉层次": "composition",
    "对象与概念的对应": "correspondence",
    "数据的视觉编码": "encoding",
}


def gallery(entries):
    lines = [
        "# 设计与映射 · Design & Mapping",
        "",
        "[仓库首页](../README.md) · [总目录](../CATALOG.md)",
        "",
        f"共 {len(entries)} 幅。点击图可打开完整图版，点击标题可查看出处和许可。",
    ]
    groups = {theme: [x for x in entries if x["design"]["theme"] == theme] for theme in THEMES}
    lines.extend(["", " · ".join(f"[{theme}](#{THEMES[theme]})" for theme in groups if groups[theme])])
    for theme, items in groups.items():
        if not items:
            continue
        lines.extend(["", f'<a id="{THEMES[theme]}"></a>', "", f"## {theme}", "",
                      "| 论文原图 | 可以借鉴什么 |", "|---|---|"])
        for item in sorted(items, key=lambda x: x["title"]):
            title = escape(item["title"]).replace("|", "&#124;")
            note = escape(item["design"]["note"]).replace("|", "&#124;").replace("\n", " ")
            preview = escape(item["preview_path"], quote=True)
            image = f'<img src="../{preview}" width="440" alt="{title}">'
            lines.append(f'| [{image}](../{item["primary_path"]}) | **[{title}](../{item["readme_path"]})**<br>{note} |')
    return lines
