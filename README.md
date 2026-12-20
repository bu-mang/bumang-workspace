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
    ├── agents/        # 따로 떨어져서 일하는 에이전트 18명
    ├── hooks/         # 작업 인계와 검증 · push 계정 확인 · 초안 분절
    ├── scripts/       # pull/push 유틸
    └── skills/        # 스킬 31개 (아래 표)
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
| `/handoff` | 작업 인계 기록 저장 또는 최신 기록에서 재개 |
| `/impact` | 계약·데이터·호출자 변경 영향 추적 |
| `/crosscheck` | 반례와 실제 근거로 교차 검토 |
| `/crew-play` | 여러 역할의 파일 분담과 통합 검증 |
| `/roundtable` | 대안과 반론을 비교해 결정 지원 |
| `/preflight` | 커밋·푸시 전 읽기 전용 Git 점검 |
| `/roadmap` | 프로젝트 계획과 구현·검증·배포 대조 |
| `/knowledge-gap` | 설명·결정·회귀 테스트 공백 진단 |
| `/quality` | 변경 범위에 맞는 로컬 테스트 실행과 판정 |
| `/summon` | 개인 에이전트 한 명 선택 |
| [`/retrospective`](.claude/skills/retrospective/SKILL.md) | 당시 결정 근거와 결과를 대조하고 다음 선택의 기준 도출 |
| [`/alignment`](.claude/skills/alignment/SKILL.md) | 개인 목표와 활동을 대조해 계속·축소·보류할 일 제안 |
| [`/deploy`](.claude/skills/deploy/SKILL.md) | 배포 준비·복원 리허설·운영 전환·데이터 대조 |
| [`/debug`](.claude/skills/debug/SKILL.md) | 오류 재현과 환경 차이 분리, 원인 검증 |
| [`/browser-qa`](.claude/skills/browser-qa/SKILL.md) | Ego에서 실제 웹 사용자 흐름 검증 |
| [`/mobile-qa`](.claude/skills/mobile-qa/SKILL.md) | 에드 · 모바일 진입·권한·복귀·기기 회귀 |
| [`/offline-sync`](.claude/skills/offline-sync/SKILL.md) | 에드 · 오프라인 큐·중복·충돌·재전송 검증 |
| [`/ai-eval`](.claude/skills/ai-eval/SKILL.md) | 아로나 · 동일 표본의 AI 품질 비교와 회귀 집계 |
| [`/model-routing`](.claude/skills/model-routing/SKILL.md) | 아로나 · 모델 선택·장애 전환·비용 검토 |
| [`/game-balance`](.claude/skills/game-balance/SKILL.md) | 모모이 · 게임 경제와 전략·난이도 검산 |
| [`/playtest`](.claude/skills/playtest/SKILL.md) | 모모이 · 플레이 관찰 설계와 실험 결과 분석 |

위 handoff부터 playtest까지 21개는 Claude에서 `/이름`, Codex에서 `$이름`으로 요청한다. 원본은 `.claude/skills/`, Codex 진입점은 `.agents/skills/`의 상대 링크다. 작업 인계는 Git에서 제외되는 `.handoffs/`에 저장한다. 예를 들어 `/handoff SoB 작업 남겨줘` 다음 세션에 `$handoff SoB 이어서 진행해줘`로 재개한다. 구현 마무리에는 quality 지침을 적용한다. 파일 저장마다 테스트를 실행하는 훅은 없다.

## 로컬 작업 흐름

bumang-workspace 루트에서 세션을 시작한다. Claude의 `.claude/settings.json`과 Codex의 `.codex/hooks.json`이 `.claude/hooks/workflow.cjs`를 공유한다. Codex에서는 `/hooks`에서 새 명령을 검토하고 신뢰해야 실행된다. 다른 위치로 옮기면 두 등록 파일의 경로를 함께 갱신한다.

| 시점 | 동작 |
|---|---|
| SessionStart | Git 변경 상태를 기준으로 잡고 직전 자동 기록의 요약과 위치 제공 |
| PostToolUse | 편집 도구가 전달한 코드 경로와 파일 지문 기록 |
| 구현 마무리 | 에이전트가 impact와 quality로 검사 범위를 정하고 로컬 검사 실행 및 결과 기록 |
| Stop | Git 변경을 대조해 미확인 변경이 있으면 같은 상태에서 한 번만 검증 요청 |
| PreCompact · SessionEnd | 자동 인계 요약 저장. Stop에서도 갱신 |

자동 기록은 Git에서 제외되는 `.handoffs/_auto/`에 세션별로 남는다. 파일 경로, 지문, Git 기준 커밋과 자기 보고한 결과만 기록하며 대화·명령·출력 본문은 저장하지 않는다. 상세 목표는 handoff로 남긴다. 자동 삭제는 없다. 루트와 바로 아래 Git 저장소, bumang-blog 아래 저장소를 조회한다. sob-vault와 일반 문서는 제외한다. 셸 변경은 Git에 보이는 범위에서만 감지하고 같은 작업 트리의 다른 세션 변경도 포함될 수 있다.

실패나 생략은 별도 표시한다. 이 흐름은 CI 통과를 강제하지 않는다. `BUMANG_VERIFY=off`는 종료 전 재확인만 끈다. 등록과 상태 전이는 `node --test .claude/hooks/tests/workflow.test.cjs`로 확인한다.

## 에이전트 18명

제품 전략은 미사토, 상세 기획은 루루슈, 제품 조사는 로렌스가 맡는다. 루리는 인프라 담당이다. 검토만 요청하면 파일을 바꾸지 않는다. 구현을 맡기면 역할별 작업 범위에서 직접 수정하고 검증한다. 메인 세션은 변경을 통합하고 커밋·푸시·배포를 담당한다. 도구 목록과 별도로 파일·명령 범위는 작업 지침으로 관리한다.

[에이전트 정의](.claude/agents/)마다 시작 자료, 판단 기준, 작업 절차, 완료 검사와 후속 평가가 있다. 메인 세션이 앞선 피드백을 전달하고 결과를 확인한다. [업무별 검증 사례](.claude/agent-evaluations.md)로 지침을 점검할 수 있다.

| 에이전트 | 담당 | 작업 범위 |
|---|---|---|
| [호무라](.claude/agents/homura.md) (`homura`) | 개인 의사결정·장기 전략 | 지정 자료로 회고와 목표 정합성 분석 · 읽기 전용 |
| [에드](.claude/agents/ed.md) (`ed`) | 모바일 엔지니어 | 지정 모바일 앱의 코드, 앱 설정, 네이티브 연동, 관련 테스트와 로컬 검사 |
| [아로나](.claude/agents/arona.md) (`arona`) | AI 엔지니어 | 지정된 모델 어댑터, 프롬프트, 검색·평가 코드, 비식별 평가 표본과 로컬 테스트 |
| [모모이](.claude/agents/momoi.md) (`momoi`) | 게임 기획자 | 지정된 게임 기획 문서, 규칙표, 밸런스 수치 제안, 플레이테스트 시나리오 |
| [미사토](.claude/agents/misato.md) (`misato`) | 제품 전략·PM·그로스 | 제품 가설, 우선순위, 로드맵, 유입·리텐션·가격 실험 계획 |
| [루루슈](.claude/agents/lelouch.md) (`lelouch`) | 서비스 기획 | 요구사항, 사용자 흐름, 정책표, 인수 조건 문서 |
| [로렌스](.claude/agents/lawrence.md) (`lawrence`) | 시장·사업성·재무 | 공개 조사는 research/에 작성, 개인 재무는 제공된 집계만 대화로 분석 |
| [튜링](.claude/agents/turing.md) (`turing`) | 아키텍처 | 아키텍처 문서, ADR 초안, 의존성 도식과 전환 계획 |
| [다빈치](.claude/agents/davinci.md) (`davinci`) | 디자인·크리에이티브 디렉션 | 브랜드·아트·모션 지침, 설계 문서, 디자인 토큰 제안, 독립 HTML·CSS·SVG 시안 |
| [나가토](.claude/agents/nagato.md) (`nagato`) | 백엔드 | 담당 서버 코드, API 계약, DB 스키마와 신규 마이그레이션, 관련 테스트 · 로컬 검사 |
| [하루히](.claude/agents/haruhi.md) (`haruhi`) | 웹 프론트엔드·기술 SEO | 담당 화면, 컴포넌트, 상태 관리, 스타일과 관련 테스트 · 로컬 검사 |
| [인](.claude/agents/yin.md) (`yin`) | QA | 테스트 코드, 합성 픽스처, 재현 사례와 검증 보고서 · 로컬 검사 |
| [루리](.claude/agents/ruri.md) (`ruri`) | 인프라·운영 | 로컬 개발 환경 설정, 컨테이너 정의, CI 구성 초안, 운영 절차서 · 로컬 검사 |
| [리츠코](.claude/agents/ritsuko.md) (`ritsuko`) | 보안·개인정보 | 지정한 정책, 코드, 비식별 자료의 읽기와 방어 검토 의견 반환 |
| [이시카와](.claude/agents/ishikawa.md) (`ishikawa`) | 데이터 | 분석 문서, ERD, 조회용 SQL 파일, 집계 코드와 합성 표본 테스트 · 로컬 검사 |
| [파츄리](.claude/agents/patchouli.md) (`patchouli`) | 문서 정합성 | 지정 문서·설정·Git 이력 대조와 지적 목록 반환 |
| [헤밍웨이](.claude/agents/hemingway.md) (`hemingway`) | 블로그 집필 | bumang-blog/drafts/의 새 초안 한 편과 그 초안 편집 |
| [잔](.claude/agents/jeanne.md) (`jeanne`) | 커리어 조사 | 비공개 sob-vault/career/에 새 조사 한 건 |

### 호무라에게 맡기는 예시

- “호무라, 지난 분기에 기능을 줄인 결정이 실제로 도움이 됐어?” → retrospective
- “호무라, 지금 내 장기 목표에 비춰 주말에 무엇을 줄이면 좋을까?” → alignment
- “호무라, 지난 프로젝트들을 돌아보고 다음 달 집중할 일을 골라줘.” → 회고 후 현재 목표와 대조

제품의 우선순위는 미사토가 검토한다. 호무라는 개인의 시간과 목표를 기준으로 여러 프로젝트를 함께 본다. 분석은 요청할 때 수행하며 개인 회고를 공개 저장소에 자동 기록하지 않는다.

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
