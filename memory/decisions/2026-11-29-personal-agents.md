---
name: 2026-11-29-personal-agents
description: 루트에 개인 에이전트 4개 — 미사토(제품 조사) · 파츄리(문서 관리) · 헤밍웨이(블로그 초안) · 잔(커리어·이직 조사, 결과는 비공개 bumang-consulting/career/에만)
metadata:
  type: decision
  scope: portfolio
  date: 2026-11-29
  status: 확정
---

# 루트에 개인 에이전트 4개

**결정**
- `~/Work/private/.claude/agents/`에 개인 에이전트 네 개를 둔다. 유저: "private에 내 개인 에이전트들을 만들래." Claude가 후보를 냈고, 유저가 셋을 고르고 하나를 더했다(커리어/이직 조사).
  - **미사토(Misato, `misato`)** — 제품 조사: 웹 조사(참고 앱, 시장·사업 모델 수치, 라이브러리·SDK, 플랫폼 정책). 결과는 `<프로젝트>/research/YYYY-MM-DD-<슬러그>.md`에 남긴다. 다른 파일은 고치지 않는다.
  - **파츄리(Patchouli, `patchouli`)** — 문서 관리자: PLANNING, GAME-DESIGN·STORY, CLAUDE.md, PROJECTS.md·decisions, 코드가 어긋난 곳을 목록으로만 돌려준다. 읽기만 한다.
  - **헤밍웨이(Hemingway, `hemingway`)** — 블로그 초안: `write-blog-post` 스킬 규칙대로 `bumang-blog/drafts/`에 초안을 백그라운드로 쓴다.
  - **잔(Jeanne, `jeanne`)** — 커리어·이직 조사: 커리어·이직 조사(공고, 회사, 연봉 수준, 요구 역량과 포트폴리오 견주기). **결과는 비공개 `bumang-consulting/career/`에만** 쓴다. `bumang-consulting/CLAUDE.md`에 `career/` 폴더를 적었다.
- 이름은 유저가 붙였다(처음 만들 때는 `researcher`, `doc-auditor`, `blog-writer`, `career-researcher`였다). 유저: "커리어 리서처는 잔(Jeanne) / 블로그 라이터는 헤밍웨이(Hemingway) / 문서 관리자는 파츄리(Patchouli) / 제품조사 리서처는 미사토(Misato)". 이름만 붙였고, 하는 일과 문체는 그대로다.
- **이름을 부르지 않아도 맡기는 기준을 루트 `CLAUDE.md`에 적었다.** Claude Code의 기본 지시가 "유저가 에이전트를 쓰라고 하거나 이름을 부를 때만 띄운다"라서, 기준을 적어 두지 않으면 알아서 맡기지 않는다. 회사 플러그인(cpf)도 스킬 설명서에 에이전트를 쓰라고 적어 두는 방식으로 돈다. 유저: "응 넣어줘."
- 넷 다 커밋·푸시하지 않고, 결정 기록(`PLANNING.md`, `memory/`)은 메인 세션에 맡긴다.

**이유**
- 이 워크스페이스에서 되풀이된 일 중, 많이 읽고 짧게 돌려주는 일만 골랐다. 에이전트는 따로 떨어져서 처음부터 일을 시작하므로, 메인 세션의 맥락이 필요한 일(결정 기록, 상담)은 맞지 않는다.
- 같은 날 sql-dojo 참고 앱 조사를 백그라운드로 돌린 것이 `researcher`의 본보기다(지금의 미사토).

**함정**
- **에이전트 정의 파일은 공개 레포(bumang-workspace)에 들어간다.** 그래서 잔의 정의에는 일반 규칙만 적고, 사적인 내용은 적지 않는다. 내용은 `bumang-consulting/`에만 쓴다.
- **bumang-consulting은 원래 개인 설정 폴더(`~/.claude-personal`, direnv)로 여는 레포다**(상담 프라이버시 분리). 루트 세션에서 잔을 돌리면 그 분리를 거치지 않고, 루트 세션의 설정(`~/.claude`)으로 돈다.
- 새 에이전트는 세션을 새로 열어야 목록에 뜰 수 있다.

**상태**: 확정.
