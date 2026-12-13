"""개인 단어장 — 본 것(노래 · 애니 · 영상 · 글)에서 뽑은 단어를 한 곳에 쌓고, 복습할 때를 정한다.

  vocab.py add <초안.json> [--text 원문] [--dry-run]
                                         새 단어만 넣는다. 일본어 읽기는 사전(Jisho)으로 확인.
                                         --text를 주면 원문에서 나온 횟수를 센다(원문은 저장하지 않는다)
  vocab.py top [개수]                    자주 나온 단어 — 작품 수, 그다음 횟수
  vocab.py quiz [개수] [--source id]     복습할 단어를 문제만(답 없이)
  vocab.py reveal <단어id>               답 보기
  vocab.py mark <단어id> ok|no           맞음 · 틀림 → 다음 복습 날짜
  vocab.py known <단어> …                이미 아는 단어로
  vocab.py status                        출처별 · 단계별 수
  vocab.py html [--source id] [-o 파일]  보기용 HTML

기록은 sob-vault/vocab/words.json 하나(VOCAB_FILE로 바꿈). 초안 모양은 SKILL.md.
"""
import argparse, html, importlib.util, json, os, random, re, sys, urllib.parse, urllib.request
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
DECK = Path(os.environ.get("VOCAB_FILE") or HERE.parents[2] / "sob-vault/vocab/words.json")
GAPS = [0, 1, 3, 7, 14, 30, 90]  # 단계마다 다음 복습까지 며칠. 마지막 단계면 외운 것으로 친다.
POS = ["명사", "동사", "형용사", "부사", "표현", "문법"]

# ── 한글 발음 — 가나에서 규칙으로 만든다. AI가 매번 지어내면 표기가 흔들린다. ──
ROWS = {
    "": "아이우에오", "k": "카키쿠케코", "s": "사시스세소", "t": "타치츠테토", "n": "나니누네노", "h": "하히후헤호",
    "m": "마미무메모", "r": "라리루레로", "g": "가기구게고", "z": "자지즈제조", "d": "다지즈데도", "b": "바비부베보", "p": "파피푸페포",
}
KANA = {"": "あいうえお", "k": "かきくけこ", "s": "さしすせそ", "t": "たちつてと", "n": "なにぬねの", "h": "はひふへほ",
        "m": "まみむめも", "r": "らりるれろ", "g": "がぎぐげご", "z": "ざじずぜぞ", "d": "だぢづでど", "b": "ばびぶべぼ", "p": "ぱぴぷぺぽ"}
SOUND = {k: (h, "aiueo"[i]) for row in KANA for i, (k, h) in enumerate(zip(KANA[row], ROWS[row]))}
SOUND |= {"や": ("야", "a"), "ゆ": ("유", "u"), "よ": ("요", "o"), "わ": ("와", "a"), "を": ("오", "o"), "ゔ": ("부", "u")}
YOON = {"き": "캬큐쿄", "し": "샤슈쇼", "ち": "챠츄쵸", "に": "냐뉴뇨", "ひ": "햐휴효", "み": "먀뮤묘", "り": "랴류료", "ぎ": "갸규교", "じ": "쟈쥬죠", "ぢ": "쟈쥬죠", "び": "뱌뷰뵤", "ぴ": "퍄퓨표"}
for k, hs in YOON.items():
    for small, h, v in zip("ゃゅょ", hs, "auo"):
        SOUND[k + small] = (h, v)
SOUND |= {"ふぁ": ("파", "a"), "ふぃ": ("피", "i"), "ふぇ": ("페", "e"), "ふぉ": ("포", "o"), "てぃ": ("티", "i"), "でぃ": ("디", "i"), "しぇ": ("셰", "e"), "じぇ": ("제", "e"), "ちぇ": ("체", "e"), "うぃ": ("위", "i"), "うぇ": ("웨", "e"), "うぉ": ("워", "o")}
LONG = {("a", "あ"), ("u", "う"), ("o", "う"), ("o", "お"), ("e", "え")}  # えい · いい는 그대로 읽는다(에이 · 이이)


def hira(s: str) -> str:
    return "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in s)


def batchim(out: str, jong: int) -> str:
    """앞 글자에 받침을 넣는다(ㄴ=4, ㅅ=19). 넣을 수 없으면 글자로 적는다."""
    if out and "가" <= out[-1] <= "힣" and (ord(out[-1]) - 0xAC00) % 28 == 0:
        return out[:-1] + chr(ord(out[-1]) + jong)
    return out + {4: "응", 19: "읏"}[jong]


def hangul(reading: str, verb: bool = False) -> str:
    s = hira(reading)
    if verb and s.endswith("いう") and len(s) == 2:  # 言う는 '유우'로 소리 난다
        return "유우"
    out, vowel, i = "", "", 0
    while i < len(s):
        c = s[i]
        last = i == len(s) - 1
        if not last and s[i:i + 2] in SOUND:
            h, v = SOUND[s[i:i + 2]]
            out, vowel, i = out + h, v, i + 2
            continue
        if c == "ー" or ((vowel, c) in LONG and not (verb and last)):  # 戸惑う의 う는 어미라 길게 읽지 않는다
            out, vowel = out + "-", ""
        elif c == "ん":
            out, vowel = batchim(out.rstrip("-"), 4) if not out.endswith("-") else out + "ㄴ", ""
        elif c == "っ":
            out, vowel = batchim(out, 19), ""
        elif c in SOUND:
            h, vowel = SOUND[c]
            out += h
        else:
            out, vowel = out + c, ""
        i += 1
    return out


# ── 기록 ──
def load() -> dict:
    return json.loads(DECK.read_text()) if DECK.exists() else {"sources": [], "words": []}


def save(deck: dict) -> None:
    DECK.parent.mkdir(parents=True, exist_ok=True)
    tmp = DECK.with_suffix(".tmp")
    tmp.write_text(json.dumps(deck, ensure_ascii=False, indent=1) + "\n")
    tmp.replace(DECK)


def today() -> str:
    return date.today().isoformat()


def key(w: dict) -> tuple:
    return (w["lang"], w["word"].lower(), hira(w.get("reading", "")))


def find(deck: dict, wid: str) -> dict:
    for w in deck["words"]:
        if w["id"] == wid:
            return w
    sys.exit(f"없는 단어 id: {wid}")


def lookup(word: str) -> list[str] | None:
    """사전에 있는 읽기들. 사전에 없으면 빈 목록, 사전에 못 닿으면 None."""
    url = "https://jisho.org/api/v1/search/words?" + urllib.parse.urlencode({"keyword": word})
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "vocab-check/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.load(r)["data"]
    except Exception:
        return None
    found = [hira(j.get("reading") or j.get("word", "")) for d in data for j in d["japanese"] if word in (j.get("word"), j.get("reading"))]
    return list(dict.fromkeys(found))


def check_draft(d: dict) -> None:
    src = d.get("source") or {}
    for k in ("id", "title", "type", "lang"):
        if not src.get(k):
            sys.exit(f"초안의 source.{k}가 없음")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", src["id"]):
        sys.exit("source.id는 소문자 · 숫자 · 하이픈만")
    for i, w in enumerate(d.get("words") or sys.exit("단어가 없음")):
        for k in ("word", "meaning", "pos"):
            if not w.get(k):
                sys.exit(f"{i + 1}번째 단어에 {k}가 없음: {w}")
        if w["pos"] not in POS:
            sys.exit(f"{w['word']}: pos는 {' · '.join(POS)} 중 하나")
        if src["lang"] == "ja" and not re.fullmatch(r"[ぁ-ゖァ-ヺー～]+", w.get("reading", "")):
            sys.exit(f"{w['word']}: reading은 가나로만")


def count_in(text: str, words: list[dict]) -> None:
    """나온 형태를 원문에서 센다. 긴 것부터 맞춰 '今日' 속의 '今'은 세지 않는다. 문법은 단어와 겹치니 따로 센다.
    초안에 count가 있으면(같은 모양인데 읽기가 다른 단어) 그대로 둔다."""
    text = re.sub(r"\s+", "", text).lower()
    for group in ([w for w in words if w["pos"] != "문법"], [w for w in words if w["pos"] == "문법"]):
        owner = {re.sub(r"\s+", "", f).lower(): w for w in reversed(group) for f in w.get("forms") or [w["word"]]}
        hits: dict[int, int] = {}
        if owner:
            for m in re.finditer("|".join(map(re.escape, sorted(owner, key=len, reverse=True))), text):
                hits[id(owner[m[0]])] = hits.get(id(owner[m[0]]), 0) + 1
        for w in group:
            if "count" not in w:
                w["count"] = hits.get(id(w), 0)
                if not w["count"]:
                    print(f"⚠ {w['word']} — 원문에서 {'、'.join(w.get('forms') or [w['word']])}를 못 찾음")


def works(w: dict) -> int:
    return len(w["seen"])


def total(w: dict, sid: str | None = None) -> int:
    return sum(s.get("count", 1) for s in w["seen"] if not sid or s["id"] == sid)


def cmd_add(a) -> None:
    draft = json.loads(Path(a.draft).read_text())
    check_draft(draft)
    if a.text:
        count_in(Path(a.text).read_text(), draft["words"])
    deck, src = load(), draft["source"]
    have = {key(w): w for w in deck["words"]}
    n = max((int(w["id"][1:]) for w in deck["words"]), default=0)
    new, again, doubt = [], [], []
    for d in draft["words"]:
        w = {"lang": src["lang"], **d}
        old = have.get(key(w))
        if old:
            again.append(old)
            old["note"] = old["note"] or d.get("note", "")
            # 같은 작품을 다시 넣으면 형태와 횟수만 새로 적는다
            here = {"id": src["id"], "forms": d.get("forms", []), "count": d.get("count", 1)}
            old["seen"] = [here if s["id"] == src["id"] else s for s in old["seen"]]
            if here not in old["seen"]:
                old["seen"].append(here)
            continue
        n += 1
        entry = {"id": f"w{n}", "lang": src["lang"], "word": d["word"], "reading": d.get("reading", ""), "hangul": "", "meaning": d["meaning"],
                 "pos": d["pos"], "note": d.get("note", ""), "check": "", "seen": [{"id": src["id"], "forms": d.get("forms", []), "count": d.get("count", 1)}],
                 "added": today(), "box": 0, "due": today(), "right": 0, "wrong": 0}
        if src["lang"] == "ja":
            entry["hangul"] = d.get("hangul") or hangul(d["reading"], d["pos"] == "동사")
            if d["pos"] != "문법":
                readings = lookup(d["word"])
                entry["check"] = "확인 못 함" if readings is None else "사전에 없음" if not readings else "사전" if hira(d["reading"]) in readings else f"다름: {'・'.join(readings)}"
                if entry["check"] != "사전":
                    doubt.append(entry)
        new.append(entry)
        have[key(entry)] = entry
    print(f"새 단어 {len(new)} · 이미 있던 단어 {len(again)}")
    for w in new:
        print(f"+ {w['word']}\t{w['reading']}\t{w['hangul']}\t{w['meaning']}\t{w['pos']}")
    if again:
        print("이미 있음:", ", ".join(w["word"] for w in again))
    for w in doubt:
        print(f"⚠ {w['word']}({w['reading']}) — {w['check']}")
    if a.dry_run:
        return print("(저장 안 함)")
    deck["words"] += new
    if not any(s["id"] == src["id"] for s in deck["sources"]):
        deck["sources"].append({k: src[k] for k in ("id", "title", "by", "type", "lang", "url") if src.get(k)} | {"added": today()})
    save(deck)
    print(f"저장함 — {DECK}")


def in_source(w: dict, sid: str | None) -> bool:
    return not sid or any(s["id"] == sid for s in w["seen"])


def cmd_quiz(a) -> None:
    due = [w for w in load()["words"] if w["due"] and w["due"] <= today() and in_source(w, a.source) and w["pos"] != "문법"]
    # 자주 틀린 것, 여러 작품에 나온 것 먼저. 같은 조건이면 섞는다
    random.shuffle(due)
    due.sort(key=lambda w: (-w["wrong"], -works(w), -total(w)))
    print(f"오늘 볼 단어 {len(due)}개 중 {min(a.n, len(due))}개")
    for w in due[: a.n]:
        print(f"{w['id']}\t{w['word']}")


def line(w: dict) -> str:
    return "\t".join(filter(None, [w["id"], w["word"], w["reading"], w["hangul"], w["meaning"], w["note"]]))


def cmd_reveal(a) -> None:
    deck = load()
    w = find(deck, a.id)
    titles = {s["id"]: s["title"] for s in deck["sources"]}
    print(line(w))
    for s in w["seen"]:
        print(f"  {titles.get(s['id'], s['id'])}: {'、'.join(s['forms']) or '-'}")


def cmd_mark(a) -> None:
    deck = load()
    w = find(deck, a.id)
    if a.result == "ok":
        w["right"] += 1
        w["box"] = min(w["box"] + 1, len(GAPS) - 1)
    else:
        w["wrong"] += 1
        w["box"] = 0
    # 틀린 단어는 내일 다시
    w["due"] = (date.today() + timedelta(days=GAPS[w["box"]] or 1)).isoformat()
    save(deck)
    print(f"{w['word']} — 단계 {w['box']}/{len(GAPS) - 1}, 다음 {w['due']}")


def cmd_known(a) -> None:
    deck = load()
    for word in a.words:
        hit = [w for w in deck["words"] if word in (w["word"], w["id"])]
        for w in hit:
            w["box"], w["due"] = len(GAPS) - 1, (date.today() + timedelta(days=GAPS[-1])).isoformat()
        print(f"{word} — {'아는 단어로' if hit else '단어장에 없음'}")
    save(deck)


def done(w: dict) -> bool:
    return w["box"] >= len(GAPS) - 1


def frequent(words: list[dict]) -> list[dict]:
    return sorted((w for w in words if w["pos"] != "문법"), key=lambda w: (-works(w), -total(w)))


def cmd_top(a) -> None:
    for w in frequent(load()["words"])[: a.n]:
        print(f"{works(w)}작품 {total(w)}번\t{w['word']}\t{w['reading']}\t{w['meaning']}{'  (외움)' if done(w) else ''}")


def cmd_status(a) -> None:
    deck = load()
    words = deck["words"]
    print(f"단어 {len(words)} · 외움 {sum(map(done, words))} · 오늘 볼 것 {sum(w['due'] <= today() and w['pos'] != '문법' for w in words)}")
    for s in deck["sources"]:
        mine = [w for w in words if in_source(w, s["id"])]
        print(f"  {s['id']}\t{s['title']}\t{sum(map(done, mine))}/{len(mine)}")


CSS = """
.ja { font-family:var(--ja) } td.ja:first-child { font-size:19px; white-space:nowrap } .ja rt { font-size:.5em }
.tools { display:flex; flex-wrap:wrap; gap:8px; margin:0 0 28px }
.card { background:var(--surface); border:1px solid var(--line); border-radius:12px; padding:28px 20px 20px; text-align:center; margin:0 0 28px }
.card .q { font:600 44px/1.3 var(--ja); min-height:58px } .card .a { min-height:56px; margin:10px 0 18px } .card .a b { font-family:var(--ja); font-weight:500; font-size:20px }
.card .n { color:var(--muted); font-size:13px } .card .row { display:flex; justify-content:center; gap:8px }
.hide-r .r, .hide-m .m { color:transparent; background:var(--soft); cursor:pointer } .hide-r .r.on, .hide-m .m.on { color:inherit; background:none }
td.f { color:var(--muted) } td.c { white-space:nowrap }
"""
JS = """
const W=JSON.parse(document.getElementById('d').textContent),$=s=>document.querySelector(s);let o=W.map((_,i)=>i),i=0,open=false;
function draw(){const w=W[o[i]];$('.q').textContent=w.word;$('.n').textContent=(i+1)+' / '+W.length;const a=$('.a');a.textContent='';
 if(open){const b=document.createElement('b');b.textContent=w.reading;a.append(b,document.createElement('br'),[w.hangul,w.meaning].filter(Boolean).join(' · '))}
 $('#show').textContent=open?'가리기':'답 보기'}
const go=d=>{i=(i+d+W.length)%W.length;open=false;draw()};
$('#show').onclick=()=>{open=!open;draw()};$('#prev').onclick=()=>go(-1);$('#next').onclick=()=>go(1);
$('#mix').onclick=()=>{for(let k=o.length-1;k>0;k--){const j=Math.floor(Math.random()*(k+1));[o[k],o[j]]=[o[j],o[k]]}i=0;open=false;draw()};
for(const [id,c] of [['#hr','hide-r'],['#hm','hide-m']])$(id).onclick=e=>{const on=document.body.classList.toggle(c);e.target.setAttribute('aria-pressed',on);document.querySelectorAll('.on').forEach(x=>x.classList.remove('on'))};
const rows=[...document.querySelectorAll('tr[data-n]')];
$('#hf').onclick=e=>{const on=e.target.getAttribute('aria-pressed')!=='true';e.target.setAttribute('aria-pressed',on);(on?[...rows].sort((a,b)=>b.dataset.n-a.dataset.n):rows).forEach(r=>r.parentNode.append(r))};
document.addEventListener('click',e=>{const t=e.target.closest('td.r,td.m');if(t)t.classList.toggle('on')});
document.addEventListener('keydown',e=>{if(e.target.tagName==='BUTTON'&&(e.key===' '||e.key==='Enter'))return;if(e.key==='ArrowRight')go(1);else if(e.key==='ArrowLeft')go(-1);else if(e.key===' '){e.preventDefault();open=!open;draw()}});
draw();
"""


def kanji_groups(words: list[dict]) -> list[tuple[str, list[dict]]]:
    by: dict[str, list[dict]] = {}
    for w in words:
        for c in dict.fromkeys(re.findall(r"[一-龯]", w["word"])):
            by.setdefault(c, []).append(w)
    return sorted(((c, ws) for c, ws in by.items() if len(ws) > 1), key=lambda x: -len(x[1]))


def cmd_html(a) -> None:
    spec = importlib.util.spec_from_file_location("html_doc", HERE.parent / "html-doc/build.py")
    doc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(doc)
    deck, e = load(), html.escape
    words = [w for w in deck["words"] if in_source(w, a.source)]
    if not words:
        sys.exit("보여 줄 단어가 없음")
    src = next((s for s in deck["sources"] if s["id"] == a.source), None)
    title = f"{src['title']} 단어장" if src else "내 단어장"
    sub = " · ".join(filter(None, [src and src.get("by"), src and src["type"], f"{len(words)}개", f"외움 {sum(map(done, words))}", today()]))
    ja = any(w["lang"] == "ja" for w in words)
    cards = [w for w in words if w["pos"] != "문법"]
    out = [f"<h1>{e(title)}</h1><p class='meta'>{e(sub)}</p>"]
    if cards:
        out.append("<section class='card' aria-label='단어 카드'><div class='n'></div><div class='q' lang='ja'></div><div class='a' aria-live='polite'></div>"
                   "<div class='row'><button id='prev'>이전</button><button id='show'>답 보기</button><button id='next'>다음</button><button id='mix'>섞기</button></div></section>")
        out.append("<div class='tools'><button id='hr' aria-pressed='false'>표에서 읽기 가리기</button><button id='hm' aria-pressed='false'>표에서 뜻 가리기</button><button id='hf' aria-pressed='false'>자주 나온 순으로</button></div>")
    shared = [w for w in frequent(words) if works(w) > 1] if not a.source else []
    if shared:
        titles = {s["id"]: s["title"] for s in deck["sources"]}
        out.append(f"<h2>여러 작품에 나온 단어 <small class='n'>{len(shared)}</small></h2><div class='scroll'><table><thead><tr><th>단어</th><th>읽기</th><th>뜻</th><th>작품 · 횟수</th><th>어디</th></tr></thead><tbody>")
        for w in shared:
            where = ", ".join(f"{titles.get(s['id'], s['id'])} {s.get('count', 1)}" for s in w["seen"])
            out.append(f"<tr><td class='ja' lang='{w['lang']}'>{e(w['word'])}</td><td class='ja r' lang='ja'>{e(w['reading'])}</td><td class='m'>{e(w['meaning'])}</td><td class='c'>{works(w)} · {total(w)}</td><td class='f'>{e(where)}</td></tr>")
        out.append("</tbody></table></div>")
    for pos in POS:
        group = [w for w in words if w["pos"] == pos]
        if not group:
            continue
        forms = any(s["forms"] for w in group for s in w["seen"])
        head = ["표현" if pos == "문법" else "단어"] + (["읽기", "한글 발음"] if ja else []) + ["뜻"] + (["나온 형태"] if forms else []) + ["횟수" if a.source else "작품 · 횟수"]
        out.append(f"<h2>{pos} <small class='n'>{len(group)}</small></h2><div class='scroll'><table><thead><tr>{''.join(f'<th>{h}</th>' for h in head)}</tr></thead><tbody>")
        for w in group:
            seen = [f for s in w["seen"] if not a.source or s["id"] == a.source for f in s["forms"]]
            note = f"<br><small>{e(w['note'])}</small>" if w["note"] else ""
            cells = f"<td class='ja' lang='{w['lang']}'>{e(w['word'])}</td>"
            if ja:
                cells += f"<td class='ja r' lang='ja'>{e(w['reading'])}</td><td class='r'>{e(w['hangul'])}</td>"
            cells += f"<td class='m'>{e(w['meaning'])}{note}</td>" + (f"<td class='ja f' lang='ja'>{e('、'.join(dict.fromkeys(seen)))}</td>" if forms else "")
            n = total(w, a.source)
            cells += f"<td class='c'>{n if a.source else f'{works(w)} · {n}'}</td>"
            out.append(f"<tr data-n='{(0 if a.source else works(w) * 10000) + n}'>{cells}</tr>")
        out.append("</tbody></table></div>")
    groups = kanji_groups(cards) if ja else []
    if groups:
        out.append("<h2>같은 한자가 들어간 단어</h2><div class='scroll'><table><tbody>")
        for c, ws in groups:
            items = "<br>".join(f"<ruby>{e(w['word'])}<rt>{e(w['reading'])}</rt></ruby> {e(w['meaning'])}" for w in ws)
            out.append(f"<tr><td class='ja' lang='ja'>{c}</td><td class='ja'>{items}</td></tr>")
        out.append("</tbody></table></div>")
    data = json.dumps([{k: w[k] for k in ("word", "reading", "hangul", "meaning")} for w in cards], ensure_ascii=False).replace("<", "\\u003c")
    out.append(f"<script type='application/json' id='d'>{data}</script>")
    path = Path(a.out) if a.out else DECK.parent / f"{a.source or 'all'}.html"
    path.write_text(doc.page(title, "\n".join(out), extra_css=CSS, script=JS if cards else ""))
    print(path.resolve())


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(required=True)

    def cmd(name, fn, *args):
        p = sub.add_parser(name)
        for names, kw in args:
            p.add_argument(*names, **kw)
        p.set_defaults(fn=fn)

    source = (["--source"], {})
    cmd("add", cmd_add, (["draft"], {}), (["--dry-run"], {"action": "store_true"}), (["--text"], {}))
    cmd("top", cmd_top, (["n"], {"nargs": "?", "type": int, "default": 20}))
    cmd("quiz", cmd_quiz, (["n"], {"nargs": "?", "type": int, "default": 10}), source)
    cmd("reveal", cmd_reveal, (["id"], {}))
    cmd("mark", cmd_mark, (["id"], {}), (["result"], {"choices": ["ok", "no"]}))
    cmd("known", cmd_known, (["words"], {"nargs": "+"}))
    cmd("status", cmd_status)
    cmd("html", cmd_html, source, (["-o", "--out"], {}))
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
