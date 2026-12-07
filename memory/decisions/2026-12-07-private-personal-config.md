---
name: 2026-12-07-private-personal-config
description: bumang-workspace(~/Work/private) 안에서 연 Claude Code 세션은 전부 개인 설정(~/.claude-personal)·개인 계정으로 돈다 — SoB MCP를 지휘소에서도 쓰려고
metadata:
  type: decision
  scope: workspace
  date: 2026-12-07
  status: 확정 · 적용함(.envrc + direnv allow, SoB MCP를 개인 설정에 등록) · 새로 켜는 세션부터 · 12-08 플러그인 figma · eli5, 스킬 ego-browser와 짝 훅(새 스페이스 막기) · vercel-react-best-practices(공개 스킬, 켬)를 개인 설정으로 옮김 · design-compare는 회사 예시를 빼고 루트 스킬로(유저 "둘 다 가져와줘") — 회사 플랫폼 플러그인은 안 옮김
---

# private 폴더 전체를 개인 설정으로

**결정 (유저, 2026-12-07)**: "private 폴더 내부에선 이 mcp 사용할 수 있게 해줘. sob-vault에서 연 세션 뿐만 아니라." → 두 안 중 **"private 전체를 개인 설정으로"**(추천안)를 고름.
- `~/Work/private/.envrc`에 `CLAUDE_CONFIG_DIR="$HOME/.claude-personal"`. direnv로 이 폴더와 그 아래(하위 레포 전부)에서 켠 `claude`는 개인 설정 · 개인 계정으로 돈다. sob-vault의 `.envrc`도 같은 값이라 그대로 둔다.
- SoB MCP(`sob`)는 **개인 설정에만**(user 범위) 등록했다. 회사와 같이 쓰는 `~/.claude`에는 없다 — 폴더 밖(회사 일) 세션에는 안 보인다.
- `.envrc`는 레포에 넣지 않았다(루트 `.gitignore`가 화이트리스트라 저절로 빠짐). 이 맥의 설정이다.

**이유**
- 유저는 하위 레포에 들어가지 않고 이 지휘소에서 모든 일을 한다. SoB를 쓰려고 sob-vault 세션을 따로 여는 건 불편하다.
- 다른 안("설정은 그대로, private에만 `.mcp.json`으로 등록")은 SoB 기록이 회사 계정 대화를 지나간다. 개인 기록은 개인 계정에서만 읽는다는 원래 이유([[2026-12-03-sob]])를 지킨다.

**따라오는 것 · 함정**
- **터미널에서 이 폴더로 들어와 `claude`를 켤 때만** 적용된다(direnv). 데스크톱 앱 · IDE 확장에서 열면 안 걸릴 수 있다.
- 개인 설정에는 처음에 거의 아무것도 없다(테마만). 회사 설정에만 있던 것:
  - 권한 모드 auto · 기본 모델 opus — **권한 모드는 유저가 직접**(`/config` 등). Claude가 대신 바꾸지 않는다.
  - 플러그인 figma · eli5, 스킬 ego-browser · vercel-react-best-practices(꺼짐). 회사 일용 플러그인 · 스킬은 옮기지 않는다.
  - **12-08 옮김**: figma · eli5 → 개인 설정에 설치(커뮤니티 마켓 추가). ego-browser · vercel-react-best-practices → `~/.claude-personal/skills/`에 같은 원본을 가리키는 링크. ego 가드 훅 → `~/.claude-personal/hooks/`에 복사해 PreToolUse(Bash)로 등록. 시안 대조 스킬은 회사 예시 · 경로 · 회사 규칙 참조를 빼고 루트 `.claude/skills/design-compare/`로(공개 레포라 회사 흔적 점검함). figma는 새 세션에서 Figma 로그인을 한 번 해야 한다.
  - 회사 플랫폼 플러그인은 아이디어만 참고한다 — 머지 전 적대적 검증, 자리 비운 동안 끝까지 밀기, 이동 중 원격으로 이어 쓰기 같은 것. 필요해지면 복사하지 않고 우리 것으로 새로 짠다.
  - 사용자 범위 훅 셋 — 회사 일용 둘과 ego 브라우저 가드. private 세션에는 해당 없음.
  - 루트 `.claude/`의 스킬 · 훅 · 에이전트는 프로젝트 것이라 그대로 뜬다.
- 숨은 네이티브 메모리 · 지난 세션 기록(`/resume`)은 설정 폴더를 따라간다. 포인터 `MEMORY.md`는 `~/.claude-personal/projects/-Users-beomhwan-Work-private/memory/`에 복사해 둠. 12-07 이전 세션은 `~/.claude` 쪽에 남는다.
- 처음 켜면 폴더 신뢰 · MCP 사용 확인을 묻는다 — 유저가 답한다.
- 사용량은 개인 계정으로 잡힌다.

**상태**: 확정 · 적용함. 이 결정을 내린 세션 자체는 `~/.claude`로 돌고 있었다 — 다음 세션부터 개인 설정.
