---
name: 2026-11-29-personal-tools-at-root
description: 개인 스킬·훅·에이전트는 전부 워크스페이스 루트 .claude/에 — 블로그 스킬·훅을 루트로 올리고 deploy-bumang은 commit-push에 합침
metadata:
  type: decision
  scope: portfolio
  date: 2026-11-29
  status: 확정
---

# 개인 스킬·훅·에이전트는 전부 루트 `.claude/`에

**결정**
- **개인 스킬, 훅, 에이전트는 전부 워크스페이스 루트 `~/Work/private/.claude/`에 둔다.** 유저: "좋아. 추천대로할게. 스킬 다 private/...로 옮기잔거지? 오케이. 일원화해줘봐."
- 그래서 이렇게 옮겼다.
  - **`write-blog-post` 스킬**: `bumang-blog/.claude/skills/`에서 루트 `.claude/skills/`로 옮겼다. 경로는 루트 기준(`bumang-blog/BLOG_GUIDE.md`, `bumang-blog/drafts/` 등)으로 고쳤다.
  - **`segment-draft.js` 훅**: 루트 `.claude/hooks/`로 옮겼다. 대상을 `bumang-blog/drafts/*.md`로 좁혔다. 다른 프로젝트의 `drafts/`에는 걸리지 않게 하기 위해서다.
  - **`guard-bumang-push.js` 훅**: 루트로 옮겨 `guard-push.js`로 넓혔다. 이제 워크스페이스의 모든 맨 `git push`를 막고 `push-personal.sh`로 안내한다.
  - **`deploy-bumang` 스킬은 없앴다.** 계정을 바꿔 push하는 부분은 `push-personal.sh`와 같았다. 다른 부분은 "프론트와 백엔드는 push가 곧 운영 배포다"라는 사실 하나였다. 이 사실은 `commit-push`·`push-repo`에 옮겨 적었다. 두 스킬은 push 전에 배포가 따라온다고 알리고, 보고할 때 GitHub Actions 결과를 붙인다.
  - **`ant-index/.claude/agents/frontend.md`는 `ant-index/docs/frontend.md`로 옮겼다.** 맨 위 머리말(`name`, `description`)이 없어서 에이전트로 읽히지 않았다. 내용도 117줄짜리 프론트엔드 사양서였다. 이 파일을 가리키던 `ant-index/CLAUDE.md`와 `ant-index/web/README.md`도 고쳤다.

**이유**
- **스킬과 훅은 세션을 연 폴더 기준으로만 로드된다.** 유저는 모든 작업을 루트(지휘소)에서 한다(루트 `CLAUDE.md` "비서 프로토콜"). 그래서 하위 레포에 둔 블로그 스킬이 이 세션 목록에 보이지 않았다. 옮기자마자 루트 세션 목록에 `write-blog-post`가 떴다.
- **"커밋푸시해줘"에 반응하는 스킬이 둘(`commit-push`, `deploy-bumang`)이었고, 계정을 바꾸는 방법도 두 갈래였다.**
- 회사와 같이 쓰는 `~/.claude/`에 두면 회사 세션에도 섞인다. 그래서 그쪽은 피했다.

**뒤집은 것**
- [[2026-07-06-thin-lens-boundary]] 1항 "스킬·훅은 제자리(루트로 옮기거나 링킹하지 않음)"와 2항 "작업은 도구가 사는 곳에서"를 뒤집었다. 그 뒤 "하위 레포로 들어가지 않고 루트에서 모든 작업을 한다"가 원칙이 됐기 때문이다. 헌법의 나머지 조항(얇은 렌즈, 미러링 안 함, 자동화는 필요 증명 후, 정본은 보이는 `memory/`)은 그대로다.

**함정**
- **bumang-workspace 레포는 공개다.** 루트 `.claude/`에 넣는 도구는 누구나 볼 수 있다. 사적인 내용이 담긴 도구는 넣지 않는다. 회사 설정과 완전히 떼려면 루트에 `.envrc`를 두고 `CLAUDE_CONFIG_DIR=~/.claude-personal`을 쓴다(bumang-consulting이 쓰는 방식). 다만 다시 로그인해야 하고, Godot MCP와 플러그인도 다시 설정해야 한다. 그래서 이번에는 하지 않았다.
- **세션을 `bumang-blog/` 안에서 열면 이 도구들이 보이지 않는다.** `bumang-blog/CLAUDE.md`에 "세션은 루트에서 연다"고 적었다.
- **같은 날 알게 된 것: bumang-blog 백엔드 push는 파일 하나짜리 커밋이어도 운영 배포가 돈다.** 2026-11-29 일회성 SQL 커밋 push로 "Deploy to EC2 with Docker"가 돌았다(성공, 5분 17초). `deploy-bumang`이 이 사실을 혼자 들고 있었는데, 루트의 `commit-push`는 몰랐다.

**상태**: 확정.
