---
name: 2026-12-14-blog-docs-repo
description: 블로그 오케스트레이터 레포를 bumang-blog-docs로 바꾸고 글 원고와 기획 노트만 둔다. 스킬 · 훅은 워크스페이스에만
metadata:
  type: decision
  scope: cross-project
  date: 2026-12-14
  status: 확정
---

# 블로그 오케스트레이터 → bumang-blog-docs

**결정 (유저, 2026-12-14)**
- "창고로만 쓰고 스킬이나 하네스 등은 워크스페이스 쪽에 몰아줘". 레포에는 글 초안 · 글쓰기 가이드 · 참고 글 · 결정 기록만 둔다.
- 이름은 처음에 `bumang-blog`로 하려다 "제 3의 이름으로 하자" → `bumang-blog-docs`(Claude가 고름). 맥의 폴더는 `bumang-blog/` 그대로.
- **통제는 전부 워크스페이스가 한다**(유저: "워크스페이스가 모든걸 통제했음 좋겠어"). 블로그 레포에 실행 · 묶기 기능을 넣는 안(`bumang-blog-hub`)은 접었다. 여러 레포를 같이 다루는 스크립트가 필요해지면 워크스페이스 `.claude/`에 만든다.

**이유**
- 묶는 일은 2026-11-29부터 워크스페이스가 한다([[2026-11-29-personal-tools-at-root]]).

**함정**
- 레포 이름 `bumang-blog`는 쓰지 않는다. 프론트 레포의 옛 이름이고 서버의 프론트 폴더가 아직 그 주소로 받는다.
- front · backend의 `.claude/settings.json`은 남겨 뒀다. 지우고 push하면 운영 배포가 돈다.
