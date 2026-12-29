#!/usr/bin/env python3
"""Extract Daily Report messages from a ChatOps HTML export into Markdown."""

from __future__ import annotations

import argparse
import re
from html.parser import HTMLParser
from pathlib import Path


class ReportParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.active = False
        self.parts: list[str] = []
        self.reports: list[str] = []
        self.link_stack: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "div" and "post-message__text" in attributes.get("class", "").split():
            self.active = True
            self.depth = 1
            self.parts = []
            return
        if not self.active:
            return

        if tag == "div":
            self.depth += 1
        elif tag == "p":
            self.parts.append("\n\n")
        elif tag == "hr":
            self.parts.append("\n\n---\n\n")
        elif tag == "li":
            self.parts.append("\n- ")
        elif tag == "code":
            self.parts.append("`")
        elif tag == "a":
            self.link_stack.append(attributes.get("href") or "")

    def handle_endtag(self, tag: str) -> None:
        if not self.active:
            return
        if tag == "a" and self.link_stack:
            href = self.link_stack.pop()
            if href:
                self.parts.append(f" ({href})")
        elif tag == "code":
            self.parts.append("`")
        elif tag == "li":
            self.parts.append("\n")
        elif tag == "p":
            self.parts.append("\n")
        elif tag == "div":
            self.depth -= 1
            if self.depth == 0:
                text = re.sub(r"[ \t]+\n", "\n", "".join(self.parts))
                text = re.sub(r"\n{3,}", "\n\n", text).strip()
                if (re.search(r"\bDaily\s+Report\b", text, re.IGNORECASE)
                        and is_target_report(text)):
                    self.reports.append(text)
                self.active = False

    def handle_data(self, data: str) -> None:
        if self.active:
            self.parts.append(data)


def is_target_report(text: str) -> bool:
    """Match the requested Fresher prefix, including mojibake HTML exports."""
    normalized = re.sub(r"\s+", " ", text)
    target = "Fresher: Ph\u1ea1m Tr\u1ea7n"
    if target.casefold() in normalized.casefold():
        return True

    try:
        repaired = normalized.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return False
    return target.casefold() in repaired.casefold()


def main() -> None:
    cli = argparse.ArgumentParser(description="Lọc Daily Report từ HTML export thành Markdown.")
    cli.add_argument("input", nargs="?", default="main.html", help="File HTML đầu vào (mặc định: main.html)")
    cli.add_argument("-o", "--output", default="daily_reports.md", help="File Markdown đầu ra")
    args = cli.parse_args()

    source = Path(args.input)
    html = source.read_text(encoding="utf-8", errors="replace")
    parser = ReportParser()
    parser.feed(html)

    # The export can contain the same post in both the channel and thread panes.
    unique_reports = list(dict.fromkeys(parser.reports))
    if not unique_reports:
        raise SystemExit(f"Không tìm thấy Daily Report trong {source}")

    output = "\n\n---\n\n".join(unique_reports) + "\n"
    Path(args.output).write_text(output, encoding="utf-8")
    print(f"Đã lọc {len(unique_reports)} daily report vào {args.output}")


if __name__ == "__main__":
    main()
