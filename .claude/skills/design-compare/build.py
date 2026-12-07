#!/usr/bin/env python3
"""시안 대조 페이지 조립기 — cards.json + 이미지 파일 → 한 장짜리 HTML.

사용: python3 build.py <cards.json> <out.html> [--artifact]
  기본: 브라우저로 바로 여는 완전한 HTML(doctype · charset · viewport 포함)
  --artifact: Artifact에 올리는 조각(겉 틀은 게시할 때 붙는다)

cards.json 모양 (아래 값은 지어낸 예):
{
  "title": "로그인 시안 대조",                       # <title> — 2~4 단어 이름
  "heading": "로그인 · 가입 화면 2건, 시안과 로컬 화면 대조",
  "lead": "2026-12-08 기준입니다. 오른쪽은 …",        # 기준일 · 어느 환경 · 커밋 여부
  "cards": [{
    "id": "#12",                                   # 앵커와 태그. 여러 장이면 "#12 · #14"
    "name": "로그인 버튼의 비활성 상태",
    "where": "로그인 화면 · 하단 버튼 · Figma 12:345",
    "design": "12-design.png",                     # cards.json 기준 상대 경로
    "local": "12-local.png",
    "note": "아이디만 넣고 비밀번호를 비운 상태로 확인했습니다.",
    "rows": [["버튼 배경", "검정", "회색 #E5E7EB", "#E5E7EB"]],   # 항목 · 고치기 전 · 시안 · 고친 뒤 실측
    "gap": "다크 모드는 시안이 없어 보지 못했습니다."     # 못 본 것 · 다른 것. 없으면 "없음"이 아니라 무엇을 봤는지 적는다
  }]
}
"""
import base64, html, json, mimetypes, os, re, sys

def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or "image/png"
    with open(path, "rb") as f:
        return f"data:{mime};base64,{base64.b64encode(f.read()).decode()}"

def anchor(card):
    # 앵커는 영문 · 숫자 · 하이픈만 — "#12 · #14" → "c-12"
    first = card["id"].split(" ")[0]
    return "c-" + (re.sub(r"[^A-Za-z0-9-]+", "", first) or "card")

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    fragment = "--artifact" in sys.argv
    if len(args) != 2:
        sys.exit("사용: python3 build.py <cards.json> <out.html> [--artifact]")
    src, out = args
    base = os.path.dirname(os.path.abspath(src))
    spec = json.load(open(src, encoding="utf-8"))
    e = html.escape
    here = os.path.dirname(os.path.abspath(__file__))
    style = open(os.path.join(here, "style.html"), encoding="utf-8").read()
    head = f"<title>{e(spec['title'])}</title>\n{style}"
    parts = ['<div class="wrap">',
             f"  <header><h1>{e(spec['heading'])}</h1><p class=\"lead\">{e(spec['lead'])}</p></header>"]
    parts.append('  <nav aria-label="카드 바로가기">' + "".join(
        f'<a href="#{anchor(c)}">{e(c["id"])}</a>' for c in spec["cards"]) + "</nav>")
    for c in spec["cards"]:
        for key in ("id", "name", "where", "design", "local", "rows", "gap"):
            if not c.get(key):
                sys.exit(f"[{c.get('id', '?')}] '{key}' 가 비었다 — 시안 · 로컬 화면 · 실측 표 · 못 본 것은 전부 필수")
        rows = "".join(
            f'<tr><th scope="row">{e(r[0])}</th><td>{e(r[1])}</td><td>{e(r[2])}</td><td class="now">{e(r[3])}</td></tr>'
            for r in c["rows"])
        note = f'  <p class="note">{e(c["note"])}</p>\n' if c.get("note") else ""
        parts.append(f'''<section class="card" id="{anchor(c)}">
  <header><p class="tag">{e(c["id"])}</p><h2>{e(c["name"])}</h2><p class="where">{e(c["where"])}</p></header>
  <div class="pair">
    <figure><figcaption>시안</figcaption><img src="{data_uri(os.path.join(base, c["design"]))}" alt="{e(c["name"])} 시안"></figure>
    <figure><figcaption>로컬 화면 (고친 뒤)</figcaption><img src="{data_uri(os.path.join(base, c["local"]))}" alt="{e(c["name"])} 로컬 화면"></figure>
  </div>
{note}  <div class="scroll"><table><thead><tr><th scope="col">항목</th><th scope="col">고치기 전</th><th scope="col">시안</th><th scope="col">고친 뒤 실측</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="gap"><b>못 본 것 · 다른 것</b> {e(c["gap"])}</p>
</section>''')
    parts.append("</div>")
    body = "\n".join(parts)
    if fragment:
        body = head + "\n" + body
    else:
        body = ('<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                '<style>body{margin:0}</style>\n' + head + '\n</head>\n<body>\n' + body + "\n</body>\n</html>\n")
    open(out, "w", encoding="utf-8").write(body)
    size = os.path.getsize(out)
    print(f"{out} · {len(spec['cards'])}장 · {size/1024/1024:.1f}MB" + (" ⚠️ 16MB 초과 — Artifact로는 못 올림" if size > 16e6 else ""))

if __name__ == "__main__":
    main()
