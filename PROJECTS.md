# 프로젝트 인덱스

매니저가 참조하는 포트폴리오 스냅샷. 새 프로젝트 추가·상태 변경 시 이 파일을 갱신한다.
_마지막 갱신: 2026-12-13_

| 프로젝트 | 한 줄 | 모멘텀 | 단계 |
|---|---|---|---|
| [sources-of-bumang](#sources-of-bumang) | SoB — 삶의 맥락(목표·영감·마음·생활·커리어)을 쌓고 엮는 내 시스템 (API·DB·MCP·앱) | 🔥 (12-03 시작) | 1단계: 적재 규약 · API · DB · MCP |
| [bumang-blog](#bumang-blog) | 개인 블로그 + 포트폴리오 (bumang.xyz) | 🔥 성능·인증·인프라 정리 (10-02~03, t4g.micro 전환) | 운영 중 · 콘텐츠/UI 개선 |
| [ant-index](#ant-index) | 주식 커뮤니티 심리 지표 | 🌱 멈춤 (제품은 07-06 트리맵이 마지막) | MVP 완료 · 시각화 피벗 |
| [zentarot](#zentarot) | 모바일 타로 앱 (애니메이션 중심) | 💤 휴면 (5주, 06-22) | 렌더링 PoC |
| [sob-vault](#sob-vault) | SoB 맥 보관소 — 인생·커리어 상담 기록, 목표 (코드 아님) | 🔥 | 기록 축적 · SoB 상류 |
| [sql-dojo](#sql-dojo) | SQL 듀오링고 모바일 게임 (Expo · iOS·안드로이드) + 생각날 때 푸는 SQL 연습 (SQLD 합격) | ⏸ 🔥를 SoB에 넘김 (12-03) | 기획 · Expo 뼈대 (`mobile/`) |
| [aloha-sql](#aloha-sql) | aloha — 눌라 섬의 관계 기반 게임 (Godot · 데스크톱). 11-29 SQL 학습 쪽은 sql-dojo로 나감 | 💤 쉼 (zentarot 다음 · 마지막 커밋 11-29) | 쉼. 다시 열면 SQL 없는 핵심 루프부터 |
| [algorithms](#algorithms) | C로 자료구조 직접 구현 → C++ (취미, 포트폴리오 순서 밖) | 🌱 (11-21 시작) | C 커리큘럼 2단계 끝, 수식 계산기 중 |

> **07-06~07-12 커밋 대부분은 인프라 정리**(Camfit·workbook 플러그인 차단, PLANNING.md 스캐폴딩)라 제품 모멘텀이 아니다. 위 모멘텀은 _제품 작업_ 기준으로 재판정한 값.
> 그 후 **07-13~07-25는 포트폴리오 전체가 정지**했고, 07-26 blog backend 장애 대응으로만 재개됐다.

모멘텀 범례: 🔥 이번 주 활발 · 🌱 최근 멈춤(1–4주) · 💤 휴면(4주+)

## 다음 순서 (2026-11-29)

1. **sql-dojo** — 지금. 서버 없음.
2. **zentarot** — sql-dojo가 끝나면. 서버를 둔다(`apps/api` 실제 배포). [[2026-11-29-portfolio-next-zentarot]]
3. **aloha** — zentarot이 끝나면. 그때까지 쉰다(Godot 데스크톱, `aloha-sql` 레포). [[2026-11-29-portfolio-next-aloha]]
4. **포토카드 만들기 앱** — aloha가 끝나면. 아직 폴더 없음. [[2026-11-29-portfolio-next-photocard]]

- 포토카드를 4번째로 민 건 Claude가 읽은 것이다. 유저는 "zentarot 다음에 aloha"라고만 했다.
- aloha가 쉬는 동안 sql-dojo에서 인물이나 회사 설정이 바뀌면 aloha 문서에도 적는다(세계의 정본은 aloha).
- "끝"의 기준(첫 스토어 출시 등)은 아직 정하지 않았다.

## 아이디어 (폴더 없음 · 순서 밖)

- **체스 AI 친구 앱** (2026-12-12) — 둘 때마다 AI 친구가 바로 알려 주는 체스 앱. 룰은 `chess.js`, 판정은 Stockfish(WASM·모바일), LLM은 "왜"만 설명한다. sql-dojo의 출제 → 채점 → 오답 틀과 같은 모양(Expo). **지금은 안 만든다** — 먼저 chess-coach-mcp로 직접 공부하며(1450 → 1800) 아쉬운 점을 적어 두고(비공개 `sob-vault/chess/app-wishlist.md`), 그 목록을 기획서로 쓴다. [[2026-12-12-chess-coach-mcp]]
- **개인 단어장** (2026-12-13) — 내가 본 것(노래 가사 · 애니 자막 · 영상)을 던지면 Claude가 단어를 통째로 뽑아 주고, 이미 아는 단어는 빼고, 콘텐츠를 넘어 하나로 쌓이는 일본어 · 영어 단어장. 출발점은 유저가 ChatGPT와 해 본 가사 단어 정리(한자 · 히라가나 · 한글 발음 · 뜻, 동사는 사전형 + 나온 형태). 비슷한 서비스가 이미 여럿 있어 사업보다는 내가 쓰는 도구다. **스킬 `/vocab`으로 시작함(12-13)** — 쌓인 단어는 나중에 SoB 휴대폰 앱의 한 화면으로 옮기는 걸 생각한다. [[2026-12-13-vocab-html-doc-skills]]

---

## bumang-blog

- **정본 매니저**: `bumang-blog/CLAUDE.md` (글 원고와 기획), 하위 `bumang-blog-{front,backend}/CLAUDE.md`
- **성격**: 글 원고 · 기획 노트 레포 1개(폴더 `bumang-blog`, 원격 `bumang-blog-docs`) + 독립 앱 레포 2개(front/backend). 각각 별도 git. 스킬 · 훅은 워크스페이스에만 둔다(12-14).
- **스택**: NestJS 10 · PostgreSQL · **TypeORM** · Next.js 14 · React 18
- **포트**: front 4000 / backend 4001
- **배포**: EC2 **t4g.micro**(ap-northeast-2, 2026-10-03 small에서 하향, 탄력적 IP) + Docker + GitHub Actions, `bumang.xyz` / `api.bumang.xyz`. 앞단 Cloudflare 프록시(WAF 봇 차단, 오리진 80·443은 CF 대역만)
- **모멘텀**: 🔥 **10-02~03 하루 집중 작업** — "블로그가 느리다"에서 출발해 이미지 최적화 복구(sharp 누락이 진범), 이미지·3D 모델 다이어트(레포 정적 파일 198→62MB, S3 37.5→10.7MB), 인증 재구성(access JWT 15분 + 기기별 refresh 세션, 사용자 서버 확정), 백엔드 메모리 373→75MB(geoip-lite·Prometheus 제거), EC2 t4g.micro 전환(월 $15→$7.6). 기능이 아니라 성능·운영·보안 정리다.
- **최근 흐름**: (11-01) 연관 포스트 권한 표시 수정(배포됨) · **분류 전면 개편(카테고리 29→16, 영어 이름) + slug 도입 + 분류 쓰기 host 전용 — 로컬 리허설까지 끝, 커밋·배포 전**(순서: 백엔드 → 프론트 → 운영 DB 재배치 SQL) · (10-03) 인증 재구성·전역 레이트리밋·WAF·보안 그룹·메모리 한도 256MB·마이그레이션 빌드 JS화·micro 전환 · (10-02) sharp·이미지 캐시·S3 워싱·업로드 압축 · (09-06) SSR 내부 직행, 401일 때만 쿠키 삭제
- **운영 주시**: ① micro 전환 직후라 며칠 뒤 스왑·컨테이너 메모리 재측정(스왑 수백 MB, 컨테이너 200MB 이상이면 부족 신호). ② KT 회선이 무료 플랜 Cloudflare를 LAX 엣지로 받음 — 감사 로그 `colo`로 LAX 비율 확인 후 유료 플랜 판단. ③ `/ko/work/anttime-swap` 500(콘텐츠 없음), 마이그레이션 누락 컬럼 2개 — PLANNING "발견했지만 손대지 않은 것".
- **매니저 노트**: 스택 시그니처에서 유일하게 **TypeORM**을 쓴다(나머지는 Drizzle). 가장 오래되고 성숙한 프로젝트. Drizzle 이관은 언젠가의 부채 정리 후보지만 운영 중이라 리스크 있음 — 급하지 않음.

## zentarot

- **정본 매니저**: `zentarot/CLAUDE.md`
- **성격**: pnpm + turbo 모노레포. `apps/mobile`(Expo RN) · `apps/api`(NestJS) · `packages/shared`(zod).
- **스택**: Expo React Native(SDK 56) · Reanimated 4 · Skia · TanStack Query · Zustand / NestJS · Drizzle · PostgreSQL
- **포트**: API 30000 / PostgreSQL 35432
- **모멘텀**: 제품 마지막 06-22 (**5주 휴면**, 포트폴리오 최장). 2.5D 렌더링 방식 확정(베이크 2.5D)하고 greybox PoC까지 진행 후 정지. 이후 커밋은 전부 chore/docs(플러그인 차단·PLANNING 스캐폴딩).
- **2026-11-29 결정**: **sql-dojo가 끝나면 다시 시작한다. 서버를 둔다**(이미 있는 `apps/api`를 실제로 배포·운영). 시작할 때 Expo SDK 56 → 58 단계 업그레이드. 배포 위치는 열림. 근거: `memory/decisions/2026-11-29-portfolio-next-zentarot.md`.
- **2026-11-30 결정**: **서버(`apps/api`)는 Kotlin + Spring Boot로 다시 만든다. 시기는 2027년 하반기**(sql-dojo는 2027년 상반기 — 유저의 2027년 목표). **스택 시그니처 이탈(의도된 이탈)** — Spring 생태계를 실제 서버로 익히려고. 대가: `packages/shared`의 zod 공유를 서버가 못 씀(OpenAPI로 타입 생성), JVM 메모리. 근거: `zentarot/PLANNING.md` 2026-11-30, [[2026-11-30-zentarot-server-spring]].
- **다음 할 일** (README 기준): 카드 이미지 에셋 + 정/역방향 의미 텍스트 채우기 · 리딩 결과/스프레드 선택 UI · 진짜 3D(r3f)·Rive는 PoC 게이트 후 결정.
- **매니저 노트**: `packages/shared`의 zod 공유 스키마 패턴이 포트폴리오에서 가장 깔끔한 프론트/백 계약 구조. 다른 프로젝트(특히 ant-index)에 이식할 가치가 있다.

## ant-index

- **정본 매니저**: `ant-index/CLAUDE.md`
- **성격**: 단일 repo, Makefile로 3서비스(crawler/server/web) 묶음.
- **스택**: NestJS · **Drizzle** · PostgreSQL 16 · Python 크롤러(requests/BS4/Playwright) · Next.js + shadcn · Docker Compose · LLM 감성분석(Gemini 2.5 Flash-Lite / Ollama Exaone 폴백)
- **포트**: PostgreSQL 5433 / server 3333
- **모멘텀**: **07-06에 6주 휴면을 깼다가 다시 멈춤** — `feat(web): 시총 트리맵 히트맵 컴포넌트·유틸` 커밋으로 트리맵 시각화에 착수한 게 마지막 제품 작업(20일 경과). 그 뒤 07-11 커밋은 chore/docs. 재개했다가 한 커밋 만에 식은 패턴.
- **다음 할 일** (README 기준): 30일 min/max 정규화 · 토스증권 크롤러 · 미국주식(나스닥) 확장 · UI 고도화/온프레미스 배포. ※ 07-06 실제 방향은 **시총 트리맵**으로, README 로드맵과 다른 축 — 의도된 피벗인지 확인 필요.
- **매니저 노트**: 포트폴리오에서 유일하게 **LLM을 제품에 내장**한 프로젝트. 감성분석 provider 추상화(Gemini↔Ollama)가 재사용 가능한 자산. 07-06 재개 이후 또 3주가 지나 데이터 파이프라인(크롤러 cron)이 아직 살아있는지 확인 필요.

## sob-vault

- **정본 매니저**: `sob-vault/CLAUDE.md`. 원격 `bu-mang/sob-vault`(비공개). **2026-12-03 `bumang-consulting`에서 이름을 바꿨다**([[2026-12-03-sob-vault-rename]]).
- **성격**: 코드 프로젝트가 **아니다.** 인생·커리어 상담 기록과 목표를 쌓는 레포. `sessions/YYYY-MM-DD-<슬러그>.md`로 세션별 append. **SoB(Source of Bumang)의 맥 쪽 상류 보관소**다 — 로컬 파일이 상류, DB는 하류([[2026-12-03-sob-local-upstream]]).
- **공개 범위**: GitHub **private**. 사적 맥락(연애·몸·돈·심리)의 **정본은 오직 여기** — public인 이 워크스페이스 레포(`memory/` 포함)엔 존재 포인터만 두고 내용은 절대 복제하지 않는다. 매니저 `.gitignore` 화이트리스트로 자동 제외됨.
- **스택/포트**: 해당 없음.
- **모멘텀**: 07-12 개설 + 첫 세션. 11-29부터 다시 쌓인다 — 상담 기록 넷(11-29, 11-30, 12-01, 12-03), 목표 정렬 `goals.md`, 잔의 조사 보고서.
- **매니저 노트**: 상담 요청이 오면 이 레포의 **최근 세션 2–3개를 먼저 읽고 이어받는다**. 매번 처음부터 캐묻지 않기 위해 만든 구조.

## sources-of-bumang

- **정본 매니저**: `sources-of-bumang/CLAUDE.md`, 기획 `sources-of-bumang/PLANNING.md`. GitHub **공개**(12-03 유저) — 원격 `bu-mang/sources-of-bumang`은 첫 푸시 때 만든다. 실제 기록은 레포에 넣지 않는다.
- **성격**: **SoB(Sources of Bumang)** — 삶의 맥락을 쌓고 엮는 내 시스템. **북마크 앱이면서 내 맥락 앱**(URL + 메타데이터를 저장하고, 맥 작업자가 요약본을 붙인다). **로컬 파일이 상류, DB는 하류**: 기기마다 공통 형태(zod 적재 규약)로 EC2의 DB에 적재한다. 창구는 Claude Code(MCP) · 휴대폰 앱 · 맥 앱 · 블로그. 맥 쪽 상류는 `sob-vault/`. [[2026-12-03-sob]] [[2026-12-03-sob-local-upstream]] [[2026-12-03-sob-build-now]]
- **동기화**: 자동은 **주 1회**, 그 밖에는 보내라고 할 때. 휴대폰에서 저장하는 링크·영상은 **바로** 올린다.
- **스택**: pnpm 모노레포 · NestJS + Drizzle + PostgreSQL · zod 공유 규약(`packages/contract`) · MCP 서버(TS) · 다음 단계에 Expo(휴대폰) · Next(블로그 시각화).
- **포트**: API 3400 / PostgreSQL 5435 (로컬).
- **모멘텀**: 🔥 2026-12-03 시작 — **🔥는 하나 규칙으로 sql-dojo에서 넘겨받았다**(유저: "지금 불타게 만들자").
- **다음 할 일**: 1단계 — ~~① 적재 규약 v1~~ **12-07 끝남**(`packages/contract`, 시험 29개 · 깔때기: 분류는 비워도 되고 맥 작업자가 채움) ② API + DB — **2-a 12-07 끝남**(DB는 C안: 장부 revisions + 지금 보기 entries, `POST /ingest`, NestJS 12 · TS 7 · PostgreSQL 19) · **2-b 12-07 끝남**(조회 · 지금 상태를 사건으로 접어 저장 · 한국어 검색 pg_trgm) · **2-c 12-07 끝남**(아이디 · 비밀번호 로그인 → 기기마다 세션, 로그인 허용 지역 스위치, 5번 틀리면 IP 밴, 감사 로그) ③ Claude Code MCP — **12-07 끝남**(도구: 저장 · 찾기 · 자세히 · 표시, 로그인은 터미널 → 키체인) ④ sob-vault 적재 도구 — **12-13 끝남**(`pnpm vault push` · MCP `sob_push`, 글 12개 들어감 · 주 1회 자동은 배포 뒤 켬) ⑤ EC2 배포 — **12-13 끝남**(`sob.bumang.xyz`, 블로그 PostgreSQL 19 공유, MCP와 주 1회 자동 보내기가 서버를 봄 · 주 1회 암호화 백업 → S3, 첫 자동 실행 성공) ⑥ 맥 요약 작업자(북마크 요약본). 계획 문서 `sources-of-bumang/docs/plan.html`.
- **매니저 노트**: ① 지금까지 중 가장 큰 프로젝트(API + 창구 넷). 1단계 끝을 "맥에서 쌓은 게 DB에 들어가고 Claude가 MCP로 찾는다"로 좁게 잡는다. ② 블로그와 같은 t4g.micro를 쓰면 DB·역할을 나누고 DB 포트는 열지 않는다. ③ 개인 기록을 읽는 MCP는 개인 설정 세션에만 연결한다 — 12-07부터 bumang-workspace 전체가 개인 설정으로 돈다(`.envrc`). ④ 레포에는 실제 기록을 넣지 않는다 — 시험 데이터는 지어낸 것만.

## sql-dojo

- **정본 매니저**: `sql-dojo/CLAUDE.md` (루틴 프로토콜), 기획 `sql-dojo/PLANNING.md`
- **성격**: **모바일 게임(아래 11-29) + SQL 연습 도구.** 연습은 Claude 가 출제·채점·기록하고, 진입점은 루트 스킬 `/sql-daily`다. **2026-11-30 SQLD 합격 뒤 매일 루틴은 그만뒀다** — 생각날 때 부른다.
- **2026-11-29**: aloha-sql에서 갈라진 **학습 게임(SQL 듀오링고)의 이름이 `sql-dojo`가 됐다.** 엔진은 **Expo React Native**(같은 날, 스택 시그니처 안 — zentarot과 같은 쪽). **뼈대는 `sql-dojo/mobile/`**(Expo SDK 58 · expo-router · TS strict · pnpm hoisted · expo-sqlite). iOS·안드로이드 둘 다 출시, 위젯도 만든다. 영어·일본어·한국어. 사업 모델은 광고 + 1회 해금 또는 구독(미정). **내 서버 없음**(리그·친구·계정 없음) — 진행 기록은 안드로이드 자동 백업 · iCloud 키-값 저장소 · 수동 내보내기. 루틴은 한 번도 돌지 않은 채 11-30에 그만뒀다(SQLD 합격). 연습 도구는 게임 옆에 둔다(레포는 2026-11-29 첫 커밋과 함께 비공개 원격 `bu-mang/sql-dojo`를 만들었다).
- **목표**: ① ~~SQLD 합격~~ → **2026-11-30 합격** ② SQL 활용능력(날짜·횟수 없이, 생각날 때).
- **스택**: PostgreSQL 16 (Docker) · bash 채점기(결과셋 diff) · python3 숙련도(Leitner). 시험은 Oracle 문법이라 차이표를 이론 카드로 병행.
- **포트**: PostgreSQL 5434
- **연습** (옛 아침 루틴): 한 번에 3문제(복습 1 · 신규 쿼리 1 · 이론 카드 1) 10~20분. 매일 하지 않고 생각날 때 `/sql-daily`로 부른다. 문제 은행은 세션 중 자라고, 오답·로그·숙련도가 파일로 쌓인다.
- **모멘텀**: 09-08 폴더 개설, 첫 커밋과 비공개 원격은 11-29. 스타터 은행 21문제(전부 실행 검증). **루틴은 한 번도 돌지 않았고 11-30에 그만뒀다(SQLD는 합격).** 11-29 aloha-sql의 SQL 데이터(Dojo 테이블 6개, 첫 주 요청)를 `content/aloha/`로 가져왔다.
- **12-03 쉰다**: 🔥를 sources-of-bumang(SoB)에 넘겼다(유저: "지금 불타게 만들자"). 다시 여는 때는 유저가 정한다. [[2026-12-03-sob-build-now]]
- **매니저 노트**: ~~유일한 "루틴형" 프로젝트 — 모멘텀은 `progress/log.md` 날짜로 본다~~ → **11-30부터 루틴형이 아니다.** 모멘텀은 다른 레포처럼 커밋으로 본다(이제 이 레포의 일은 게임이다). 리마인더 자동화 검토도 끝났다.

## aloha-sql

- **정본 매니저**: `aloha-sql/CLAUDE.md`, 기획 `aloha-sql/PLANNING.md`
- **게임 제목**: **알로하 SQL: 눌라 섬 워케이션** (레포 이름 `aloha-sql`, 2026-10-04에 `sql-office`에서 변경)
- **순서 (2026-11-29)**: 3번째. sql-dojo와 zentarot이 끝나면 다시 시작한다. 그동안 쉰다. 다시 열면 먼저 Godot·godot-sqlite 호환을 보고, SQL 없는 핵심 루프를 정한다([[2026-11-29-portfolio-next-aloha]]).
- **성격**: 포트폴리오 첫 **게임**. **2026-11-29부터 aloha — 눌라 섬을 무대로 한 관계 기반 게임**(회사 Dojo, 동료들). 핵심 루프는 아직 정하지 않았다. 원래는 6인 스타트업의 첫 데이터 분석가가 되어 데이터 요청을 SQL로 해결하는 게임이었다. 2026-11-28 주안점을 학습 → 재미(캐릭터와의 유대와 성장)로 옮겼고, 2026-11-29 둘로 나눴다 — 학습 게임(SQL 듀오링고)은 **`sql-dojo`**(Expo 모바일)로 나갔고 **이 레포는 aloha의 것으로 남았다**(확정, [[2026-11-29-aloha-sql-split]]). 열린 것은 원격 레포 이름과 게임 제목뿐이다(제목은 바꿀 생각이지만 일단 둔다). 레포에는 학습 게임 시절의 SQL 임시 화면이 남아 있고, SQL 데이터(`data/db/`·`data/requests/`)는 sql-dojo가 가져갔다(`sql-dojo/content/aloha/`). **플랫폼은 2026-11-27부터 일단 데스크톱(맥·윈도우)**, 화면은 가로 16:9.
- **스택**: **Godot 4.7(기본판) · C++(GDExtension)을 자주 씀**(2026-11-17 Unity 6 · C# · UI Toolkit에서 바꿈) · 3D + 2D(데이브 더 다이버식 — 2026-11-28부터 **걸어 다니는 사무실**에 손그림 2D 캐릭터. 동료를 3D로 할지 2.5D 느낌으로 할지는 열림) · 내장 SQLite(지금 godot-sqlite 4.9 플러그인 — SQL 화면과 함께 빠질 수 있음). 서버·계정 없음(전부 로컬). 플랫폼은 일단 데스크톱(맥·윈도우) — 10-04의 "모바일 세로 정본"을 11-27에 뒤집음.
- **포트**: 해당 없음.
- **스택 이탈**: 시그니처(NestJS·Next·TS·Drizzle·PostgreSQL)를 **하나도 안 쓴다 — 의도된 이탈.** 처음엔 "언젠가 큰 게임도 만들 것"이라는 학습 투자로 Unity를 골랐다가, 2026-11-17 Godot으로 바꿨다(결제가 있으면 Unity라는 규칙도 폐기). SQLite는 앱 내장용.
- **모멘텀**: **2026-11-29부터 쉰다**(포트폴리오 순서 3번째, [[2026-11-29-portfolio-next-aloha]]). 11-29 둘로 나누고 회사 이름을 Dojo로 바꿨다. 파츄리(문서 관리 에이전트) 점검으로 문서 정합성을 맞췄다. 11-28 유저의 스케치대로 로우파이 UI(왼쪽 동료, 오른쪽 MISSION · 쿼리 · 결과)와 인물 데이터(`data/characters.json`, 11명)를 넣었다. 11-27 유저가 Codex와 노라 요청 1번까지 도는 SQL 임시 화면을 만들었다. 11-26 Unity → Godot(마지막 Unity 상태는 태그 `unity-final`). 원격은 `bu-mang/aloha-sql`(비공개). 판매 방식은 데스크톱으로 바꾸며 다시 열렸다(앱스토어 전제였던 3,400원 해금이 흔들림).
- **다음 할 일**: 쉰다(zentarot 다음). 다시 열면 ① Godot·godot-sqlite 호환 확인 ② SQL 없는 핵심 루프 정하기 ③ SQL 임시 화면과 남은 SQL 데이터 걷어내기 ④ 게임 제목 다시 정하기. 키보드 시험 파일은 11-29에 지웠다.
- **매니저 노트**: ① **범위 팽창이 이 기획의 기본 성향** — 기획 대화가 Steam 정본·회사 성장 시뮬까지 부풀었다가 유저가 되돌렸다. `PLANNING.md`의 "만들지 않는 것 목록"이 방어선. ② **세계(회사 Dojo, 섬, 인물)의 정본은 aloha인데, 쉬는 동안 그 세계를 먼저 쓰는 건 sql-dojo다** — sql-dojo에서 바뀐 설정은 aloha 문서에도 적는다. ③ ~~최대 미지수는 모바일 SQL 입력 UX~~ — 2026-11-27 데스크톱으로 바꾸며 사라졌다. 화면 방향은 같은 날 16:9로 닫혔고, 판매 방식은 열려 있다. ④ 유저가 Claude와 Codex(GPT)를 함께 쓴다 — Codex가 만든 것은 문서(PLANNING)와 코드가 어긋나지 않는지 확인한다(파츄리에게 맡길 수 있다).

---

## algorithms

- **정본 매니저**: `algorithms/CLAUDE.md`. 커리큘럼 `algorithms/studies/C_CURRICULUM.md`, 공부 기록 `algorithms/studies/`. 원격 `bu-mang/algorithms`(비공개, 2026-11-29).
- **목표**: **PCCP(프로그래머스 코딩전문역량인증) Lv.3 이상, 권장 Lv.4**(2026-11-29 유저). **2027년 상반기에 C/C++로**(2026-11-30 유저). **응시 언어는 C++**(2026-12-01 유저: "C++로 할거야" — 응시 언어 6개 중 하나, [[2026-12-01-pccp-cpp]]).
- **성격**: **취미 — 포트폴리오 순서 밖에서 계속 들고 간다**(2026-11-29 유저: "c/c++ 학습을 통해 알고리즘 실력높이는 것도 계속 들고갈 취미(?)의 영역이야"). 유저는 이 과정에서 CS 지식이 쌓인다고 본다. 사이드 "프로젝트"가 아니라서 🔥 하나 규칙([[2026-11-29-algorithms-hobby]])과 따로 센다.
- **스택**: C(clang `-Wall -Wextra`) → 커리큘럼을 마치면 C++. 서버·DB 없음.
- **커리큘럼**: 입출력 → 계산기 → 포인터 → 단일 연결 리스트 → 연결 리스트 TODO → 배열 스택·원형 큐 → 동적 배열 → 이진 탐색 트리 → 이진 힙 → 문자열 키 해시 맵 → C++로 넘어가기. 단계마다 실제로 쓰는 작은 프로그램(실행 취소, 프린터 대기열, CSV 분석기, 연락처, 단어 빈도)이 붙는다.
- **포트**: 해당 없음.
- **스택 이탈**: 시그니처 밖 — 의도된 이탈(학습용).
- **모멘텀**: 2026-11-21 시작. 별찍기(`stars.c`)와 사칙연산 계산기(`simple_calc.c`)를 만들었다. 수식 계산기(`expr_calc.c`, 스펙 `studies/expr_calc.md`)는 11-26부터 만드는 중이다(아직 컴파일 안 됨 — 만드는 중이라 정상).
- **다음 할 일**: 수식 계산기 → 3단계 포인터. 커리큘럼이 끝나면 PCCP형 문제 풀이 단계가 필요하다(지금 커리큘럼에는 없다).
- **매니저 노트**: ① ~~git이 없다~~ — 2026-11-29 독립 레포로 만들고 비공개 원격에 올렸다. 이제 세션 브리핑과 `/commit-push`가 이 폴더를 본다. ② 커리큘럼은 **자료구조 구현**이다. PCCP가 재는 **알고리즘 문제 풀이**(구현·탐색·DP·그래프)는 아직 없다. ③ aloha의 C++(GDExtension)과 이어진다 — 쉬는 aloha가 다시 열릴 때 C++이 몸에 붙어 있다. ④ 실행 파일(`stars`, `simple_calc`)은 `.gitignore`로 뺐다. 새 과제를 만들면 이름을 추가한다. 빈 폴더 `data_structures/`는 git에 안 잡힌다.
