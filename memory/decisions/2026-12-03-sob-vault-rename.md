---
name: 2026-12-03-sob-vault-rename
description: bumang-consulting → sob-vault 이름 바꿈 — SoB의 맥 쪽 상류 보관소
metadata:
  type: decision
  scope: portfolio
  date: 2026-12-03
  status: 완료(같은 날)
---

# bumang-consulting → sob-vault

**결정 (유저, 2026-12-03)**
- 맥의 상류 보관소 이름을 **sob-vault**로 한다("sob-vault로 하자"). 시점은 **지금**("지금").
- bumang-consulting이 그대로 보관소가 된다. 새로 만들지 않고 이름만 바꾼다. [[2026-12-03-sob-local-upstream]]

**한 것**
- GitHub `bu-mang/bumang-consulting` → `bu-mang/sob-vault`(비공개 유지, 옛 주소는 GitHub이 넘겨준다).
- 로컬 `~/Work/private/bumang-consulting` → `~/Work/private/sob-vault`, 원격 주소 변경, `direnv allow` 다시.
- Claude 세션 기록 폴더(`~/.claude-personal/projects/`, `~/.claude/projects/`)의 `…-bumang-consulting` → `…-sob-vault`.
- 살아 있는 문서: 루트 `CLAUDE.md`·`PROJECTS.md`·`memory/preferences.md`, 에이전트 셋(잔·미사토·파츄리), 보관소 `CLAUDE.md`.

**고치지 않은 것**
- 지난 상담 기록과 지난 결정 파일 속 `bumang-consulting`은 그대로 둔다. 그때의 이름이다.

**상태**: 완료.
