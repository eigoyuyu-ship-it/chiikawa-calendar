#!/usr/bin/env python3
"""Weekly scan for the Chiikawa history DB.

Fetches the official information hub (chiikawa-info.jp) top page and the
Ichiban Kuji Club site, extracts dated headlines, and diffs them against
the previous snapshot in scan_state.json. New items are written to
scan_reports/YYYY-MM-DD.md for a human to triage into the JSON ledgers
(src/data/history/*.json).

Scope is deliberately narrow (see docs/WEEKLY_SCAN.md):
- chiikawa-info.jp top page: new series / collab / event announcements
- 1kuji.com top page: new Ichiban Kuji announcements (title match on ちいかわ)
SKU-level product lists are NOT tracked.
"""
import datetime
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STATE = ROOT / "scan_state.json"
REPORTS = ROOT / "scan_reports"

SOURCES = [
    {
        "name": "ちいかわインフォ（公式総合情報サイト）",
        "url": "https://chiikawa-info.jp/",
        "kind": "info",
    },
    {
        "name": "一番くじ倶楽部（BANDAI SPIRITS公式）",
        "url": "https://1kuji.com/",
        "kind": "kuji",
    },
]


def fetch(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/126.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Language": "ja,en;q=0.8",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", "replace")


def extract_info_items(page: str) -> list[str]:
    """chiikawa-info top page: headline texts live in <h3> blocks."""
    items = []
    for m in re.finditer(r"<h3[^>]*>(.*?)</h3>", page, re.S):
        text = re.sub(r"<[^>]+>", "", m.group(1))
        text = html.unescape(text).strip()
        text = re.sub(r"\s+", " ", text)
        if text:
            items.append(text)
    return items


def extract_kuji_items(page: str) -> list[str]:
    """1kuji top page: keep only Chiikawa-related product titles."""
    items = []
    for m in re.finditer(r"一番くじ\s*ちいかわ[^<\"']*", page):
        text = html.unescape(m.group(0)).strip()
        if text and text not in items:
            items.append(text)
    return items


def main() -> int:
    jst = datetime.timezone(datetime.timedelta(hours=9))
    today = datetime.datetime.now(jst).date().isoformat()
    state = {}
    if STATE.exists():
        state = json.loads(STATE.read_text(encoding="utf-8"))

    new_state = {}
    report_lines = [f"# 週次走査レポート {today}", ""]
    any_new = False

    for src in SOURCES:
        try:
            page = fetch(src["url"])
        except Exception as e:  # noqa: BLE001 - report and continue
            report_lines += [f"## {src['name']}", f"- 取得失敗：{e}"]
            if src["kind"] == "info":
                report_lines.append(
                    "- 注記：ちいかわインフォは通常のHTTPクライアントを403で弾くため、"
                    "この失敗が出た週はブラウザ経由でトップページの見出しを取得し、"
                    "前回レポートと目視で差分を取ること（手順は docs/WEEKLY_SCAN.md）"
                )
            report_lines.append("")
            new_state[src["kind"]] = state.get(src["kind"], [])
            continue
        items = extract_info_items(page) if src["kind"] == "info" else extract_kuji_items(page)
        new_state[src["kind"]] = items
        prev = set(state.get(src["kind"], []))
        fresh = [i for i in items if i not in prev]
        report_lines += [f"## {src['name']}", f"- 現在の見出し数：{len(items)}／新規：{len(fresh)}件"]
        for i in fresh:
            report_lines.append(f"- 新規：{i}")
            any_new = True
        report_lines.append("")

    report_lines += [
        "## 振り分け手順",
        "- 年次シリーズの新弾・変更 → src/data/history/series.json に追記（変更は changes に残す）",
        "- 一番くじの新エディション・続報 → src/data/history/kuji.json に追記",
        "- 新規コラボ → src/data/history/collabs.json に追記",
        "- 再販の記録は年次テーマシリーズ分のみ。SKU単位の新作は記録しない",
        "- 追記後は npm run build → git push で再公開し、本番で確認する",
    ]

    REPORTS.mkdir(exist_ok=True)
    report_path = REPORTS / f"{today}.md"
    report_path.write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    STATE.write_text(json.dumps(new_state, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"report: {report_path}")
    print("new items found" if any_new else "no new items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
