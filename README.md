# bumang-workspace

[![bumang-workspace에서 대화하면 내 작업 소스코드는 프로젝트 레포들에 보관하고 참조하며, 내 삶의 맥락은 sob-vault로, 링크는 SoB 서버로 간다](memory/architecture/workspace-and-sob.svg)](memory/architecture/workspace-and-sob.md)

여러 개인 사이드 프로젝트를 **한 층 위에서 관장하는 매니저 레이어**다. 개별 프로젝트의 코드가 아니라, 그 프로젝트들을 총괄하는 **AI 비서(포트폴리오 매니저)의 뇌**가 여기에 산다.

이 레포에는 하위 프로젝트의 소스가 들어있지 않다. 하위 프로젝트(sources-of-bumang·bumang-blog·zentarot…)는 각자 독립 git repo이고, 여기서는 `.gitignore` 화이트리스트로 제외된다. 이 레포가 담는 건 **매니저 레이어뿐** — 규칙(`CLAUDE.md`), 스냅샷(`PROJECTS.md`), 장기기억(`memory/`), 자동화와 에이전트(`.claude/`).

## 구조

```
bumang-workspace/
├── CLAUDE.md          # 매니저의 뇌 — 역할·경향·프로토콜
├── PROJECTS.md        # 포트폴리오 스냅샷 — 스택·상태·다음 할 일
├── memory/            # 비서의 장기기억 (보이고, 안 휘발됨)
│   ├── preferences.md #   유저 성향 · 매니저 행동 규칙
│   ├── architecture/  #   레포 사이의 관계 (맨 위 그림)
│   └── decisions/     #   README.md = 인덱스(항상 로드) + 1결정 1파일(온디맨드)
└── .claude/
    ├── settings.json      # 훅 등록
    ├── session-brief.sh   # 세션 시작 시 오늘자 활동 브리핑 생성
    ├── agents/        # 따로 떨어져서 일하는 에이전트 4개
    ├── hooks/         # 잘못된 계정의 push 막기 · 블로그 초안 문장 나누기
    ├── scripts/       # pull/push 유틸
    └── skills/        # 스킬 10개 (아래 표)
```

## "비서"가 하는 일

Claude Code로 이 루트에서 세션을 열면, 개별 구현자가 아니라 **포트폴리오 매니저**로 동작한다.

- **회상** — 세션 시작 시 `SessionStart` 훅이 하위 레포의 오늘자 활동(🔥 활발 / 🌱 최근 멈춤 / 💤 휴면)을 git에서 즉석 생성해 브리핑으로 주입한다. 정적 문서가 아니라 매번 새로 계산되므로 절대 낡지 않는다.
- **포착** — 의사결정이 나오면 즉시 `memory/decisions/`에 **파일 하나 + 인덱스 한 줄**로 남긴다. 재생성 가능한 것(파일 트리·커밋 로그)은 저장하지 않고, **재생성 불가한 것(결정·이유·성향)**만 남긴다.
- **컨설팅** — 단일 프로젝트 질문이라도 다른 프로젝트와의 관계(중복 노력·이식 가능한 해법·스택 일관성)를 함께 본다.

기억이 쌓여도 **매 세션 읽는 양은 늘지 않는다.** 항상 로드하는 건 `decisions/README.md` 인덱스(1결정 = 1줄)뿐이고, 본문은 필요할 때만 연다. 인덱스가 300줄을 넘으면 옛 결정을 `archive/`로 강등해 상시 로드분을 상수로 고정한다 — 요약해서 줄이는 게 아니라 **총량과 로드량을 분리**하는 방식이다.

## 스킬

이 루트에서 쓰는 자체 워크플로우. 레포를 다루는 앞의 넷은 하위 레포를 **동적 탐색**하므로 새 프로젝트를 추가해도 자동 포함된다.

| 스킬 | 하는 일 |
|---|---|
| `/pull-all` | 하위 레포 전부 안전 최신화 (`--ff-only`, dirty·diverged는 건너뜀) |
| `/commit-all` | 커밋 안 된 변경을 레포별로 커밋만 (비밀 점검·Conventional Commits) |
| `/commit-push` | 커밋 + 전부 push (커밋+푸시 통합 정본) |
| `/push-repo` | 지목한 레포 하나만 push |
| `/html-doc` | 마크다운 글을 HTML 파일 한 장으로 (목차 · 다크 모드 · 인쇄) |
| `/write-blog-post` | 블로그 글 초안 쓰기 |
| `/design-md` | 프로젝트 화면의 디자인 시스템을 `DESIGN.md` 한 장으로 잡기 |
| `/design-compare` | Figma 시안과 실제 화면을 나란히 놓고 비교하는 페이지 |
| `/vocab` | 일본어 · 영어 단어장 — 쌓기 · 퀴즈 · HTML로 뽑기 |
| `/sql-daily` | 생각날 때 푸는 SQL 문제 |

## 에이전트

많이 읽고 짧게 돌려주는 일을 맡는다. 메인 세션과 따로 일하고 결과만 돌려준다.

| 에이전트 | 하는 일 |
|---|---|
| 미사토 (`misato`) | 제품 조사 — 참고 앱 · 시장 · 라이브러리 · 정책 |
| 파츄리 (`patchouli`) | 문서와 코드가 어긋난 곳 찾기 (읽기만) |
| 헤밍웨이 (`hemingway`) | 블로그 초안 |
| 잔 (`jeanne`) | 커리어 조사 |

## 관장 중인 프로젝트

스냅샷은 [`PROJECTS.md`](./PROJECTS.md) 참조.

| 프로젝트 | 한 줄 | 레포 |
|---|---|---|
| sources-of-bumang (SoB) | 삶의 맥락을 쌓고 엮는 내 시스템 (API · DB · MCP) | [sources-of-bumang](https://github.com/bu-mang/sources-of-bumang) |
| sob-vault | SoB의 맥 쪽 글 보관소 (코드 아님) | sob-vault 🔒 |
| bumang-blog | 개인 블로그 + 포트폴리오 ([bumang.xyz](https://bumang.xyz)) | [글 · 기획](https://github.com/bu-mang/bumang-blog-docs) · [front](https://github.com/bu-mang/bumang-blog-front) · [backend](https://github.com/bu-mang/bumang-blog-backend) |
| ant-index | 주식 커뮤니티 심리 지표 (시총 트리맵 히트맵으로 피벗 중) | [ant-index](https://github.com/bu-mang/ant-index) |
| sql-dojo | SQL을 배우는 모바일 게임 (Expo) | sql-dojo 🔒 |
| zentarot | 모바일 타로 앱 (애니메이션 중심) | zentarot 🔒 |
| aloha | 섬을 무대로 한 관계 기반 게임 (Godot) | aloha-sql 🔒 |
| algorithms | C로 자료구조 직접 구현 → C++ | algorithms 🔒 |

> 🔒 = private repo (외부에서는 비공개).

---

_이 레포는 Claude Code와 함께 운영되는 실험적 "AI 매니저 레이어"다. 자세한 운영 규칙은 [`CLAUDE.md`](./CLAUDE.md)에 있다._
