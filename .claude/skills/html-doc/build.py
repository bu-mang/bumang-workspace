# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown>=3.7,<4"]
# ///
"""마크다운 하나 → HTML 파일 하나. 바깥 파일을 부르지 않아 어디서나 열린다.

  uv run build.py <글.md> [-o 결과.html] [--title 제목] [--toc]
"""
import argparse, base64, html, re, sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
CSP = "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:"


def page(title: str, body: str, *, lang="ko", extra_css="", script="") -> str:
    """단어장(vocab.py)도 이 틀을 쓴다."""
    css = (HERE / "style.css").read_text()
    return (
        f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<meta http-equiv="Content-Security-Policy" content="{CSP}">'
        f"<title>{html.escape(title)}</title><style>\n{css}{extra_css}</style></head>\n"
        f"<body><main>\n{body}\n</main>{f'<script>{script}</script>' if script else ''}</body></html>\n"
    )


def split(text: str) -> tuple[str | None, str]:
    """SoB 머리말은 빼고, 첫 # 줄을 제목으로 뗀다."""
    text = re.sub(r"\A---[ \t]*\r?\n(?:.*?\r?\n)?---[ \t]*(?:\r?\n|\Z)", "", text, flags=re.S).strip()
    m = re.match(r"#[ \t]+(.+?)[ \t]*(?:\r?\n|\Z)", text)
    return (m[1], text[m.end():].strip()) if m else (None, text)


def convert(text: str, toc: bool) -> tuple[str, str]:
    import markdown

    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc"],
                           extension_configs={"toc": {"toc_depth": "2-3", "slugify": lambda s, sep: re.sub(r"[^\w가-힣]+", sep, s).strip(sep).lower()}})
    # 글 속의 HTML은 태그로 살리지 않고 글자 그대로 보인다(조사 글에는 남의 문장이 섞인다).
    md.preprocessors.deregister("html_block")
    md.inlinePatterns.deregister("html")
    # GitHub처럼 글 바로 밑에 붙은 목록 · 표도 목록 · 표로 읽는다.
    lines, out, fence = text.splitlines(), [], False
    item = re.compile(r"\s*(?:[-*+]|\d+\.)\s+")
    for line in lines:
        if re.match(r"\s*(```|~~~)", line):
            fence = not fence
        prev = out[-1] if out else ""
        starts = (item.match(line) and not item.match(prev) and not prev.startswith((" ", "\t"))) or (line.startswith("|") and not prev.startswith("|"))
        if not fence and prev.strip() and starts and not line.startswith(" "):
            out.append("")
        # 두 칸 들여 쓴 목록을 네 칸으로
        if not fence and (m := re.match(r"( +)(?=(?:[-*+]|\d+\.)\s)", line)):
            line = " " * (4 * max(1, round(len(m[1]) / 2))) + line.lstrip()
        out.append(line)
    body = md.convert("\n".join(out))
    body = re.sub(r'href="\s*(?:javascript|data|vbscript):[^"]*"', 'href="#"', body, flags=re.I)
    body = body.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    body = re.sub(r"<li>\[ \] ", "<li>☐ ", re.sub(r"<li>\[[xX]\] ", "<li>☑ ", body))
    return body, (f'<nav class="toc" aria-label="목차">{md.toc}</nav>' if toc else "")


def inline_svg(body: str, folder: Path) -> str:
    """글과 같은 폴더의 svg만 안에 넣는다. 그 밖의 이미지는 그대로 막힌다(CSP)."""
    def put(m: re.Match) -> str:
        f = folder / m[1]
        return f'src="data:image/svg+xml;base64,{base64.b64encode(f.read_bytes()).decode()}"' if f.is_file() and not f.is_symlink() else m[0]
    return re.sub(r'src="([\w가-힣-]+\.svg)"', put, body)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("src", type=Path)
    ap.add_argument("-o", "--out", type=Path)
    ap.add_argument("--title")
    ap.add_argument("--toc", action="store_true")
    a = ap.parse_args()
    found, text = split(a.src.read_text())
    title = a.title or found or a.src.stem
    body, toc = convert(text, a.toc)
    body = inline_svg(body, a.src.parent)
    out = a.out or a.src.with_suffix(".html")
    if out.resolve() == a.src.resolve():
        sys.exit("결과가 원본과 같은 파일임")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(title, f'<h1>{html.escape(title)}</h1>\n<p class="meta">{date.today():%Y-%m-%d} · {html.escape(a.src.name)}</p>\n{toc}\n{body}'))
    print(out.resolve())


if __name__ == "__main__":
    main()
