#!/usr/bin/env python3
"""Render acceptance results and optional browser evidence as one HTML file."""

import argparse
import base64
import html
import json
from pathlib import Path
from string import Template

TEMPLATE = Path(__file__).resolve().parents[1] / "assets/templates/report.html"
STATUSES = {"通过", "没通过", "没测"}


def escape(value):
    return html.escape(str(value))


def row(identifier, check, status, result):
    if status not in STATUSES or not str(result).strip():
        raise ValueError(f"{identifier} 缺少有效状态或实际结果")
    return (
        f"<tr><th scope='row'>{escape(identifier)}</th><td>{escape(check)}</td>"
        f"<td>{escape(status)}</td><td>{escape(result)}</td></tr>"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--shots", action="append", default=[], type=Path)
    args = parser.parse_args()
    data = json.loads(args.results.read_text(encoding="utf-8"))
    rows, figures, untested, statuses = [], [], [], []

    def add_check(identifier, check, status, result):
        rows.append(row(identifier, check, status, result))
        statuses.append(status)
        if status == "没测":
            untested.append(f"<li>{escape(identifier)}：{escape(result)}</li>")

    for check in data["checks"]:
        add_check(check["id"], check["check"], check["status"], check["result"])

    for index, path in enumerate(args.shots, start=1):
        shots = json.loads(path.read_text(encoding="utf-8"))
        for result in shots["results"]:
            width, status = result["width"], result["status"]
            label = f"{shots['url']} · {width} px"
            if status == "没测":
                detail = result["reason"]
                if result.get("install"):
                    detail += f" 手动安装：{result['install']}"
            else:
                detail = f"页面宽 {result['scrollWidth']}px，视口宽 {result['clientWidth']}px"
                if result.get("httpStatus") is not None:
                    detail += f"，HTTP {result['httpStatus']}"
                screenshot = Path(result["screenshot"]).read_bytes()
                if not screenshot.startswith(b"\x89PNG\r\n\x1a\n"):
                    raise ValueError(f"{label} 的截图不是 PNG")
                encoded = base64.b64encode(screenshot).decode("ascii")
                caption = escape(f"{label} · {status}")
                figures.append(
                    f'<figure><img src="data:image/png;base64,{encoded}" alt="{caption}">'
                    f"<figcaption>{caption}</figcaption></figure>"
                )
            add_check(f"WEB-{index}-{width}", label, status, detail)

    if "没通过" in statuses:
        summary = "没通过"
    elif not statuses or "没测" in statuses:
        summary = "验收待补齐"
    else:
        summary = "全部通过"

    report = Template(TEMPLATE.read_text(encoding="utf-8")).substitute(
        project=escape(data["project"]),
        version=escape(data["version"]),
        summary=summary,
        rows="\n".join(rows),
        screenshots="\n".join(figures) or "<p>没有截图。</p>",
        untested=f"<ul>{''.join(untested)}</ul>" if untested else "<p>无。</p>",
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
