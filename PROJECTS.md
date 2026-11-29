# 프로젝트 인덱스

매니저가 참조하는 포트폴리오 스냅샷. 새 프로젝트 추가·상태 변경 시 이 파일을 갱신한다.
_마지막 갱신: 2026-11-29_

| 프로젝트 | 한 줄 | 모멘텀 | 단계 |
|---|---|---|---|
| [bumang-blog](#bumang-blog) | 개인 블로그 + 포트폴리오 (bumang.xyz) | 🔥 성능·인증·인프라 정리 (10-02~03, t4g.micro 전환) | 운영 중 · 콘텐츠/UI 개선 |
| [ant-index](#ant-index) | 주식 커뮤니티 심리 지표 | 🌱 멈춤 (제품은 07-06 트리맵이 마지막) | MVP 완료 · 시각화 피벗 |
| [zentarot](#zentarot) | 모바일 타로 앱 (애니메이션 중심) | 💤 휴면 (5주, 06-22) | 렌더링 PoC |
| [bumang-consulting](#bumang-consulting) | 인생·커리어 상담 기록 (코드 아님) | 🌱 (07-12 개설) | 기록 축적 |
| [sql-dojo](#sql-dojo) | SQL 듀오링고 모바일 게임 (Expo · iOS·안드로이드) + 매일 아침 SQL 루틴 | 🔥 (11-29 게임 이름이 됨) | 기획 · Expo 뼈대 (`mobile/`) |
| [aloha-sql](#aloha-sql) | aloha — 눌라 섬의 관계 기반 게임 (Godot · 데스크톱). 11-29 SQL 학습 쪽은 sql-dojo로 나감 | 🔥 (11-27 마지막 커밋) | 기획 재정리 (SQL 없는 하루를 아직 안 정함) |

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

---

## bumang-blog

- **정본 매니저**: `bumang-blog/CLAUDE.md` (오케스트레이터), 하위 `bumang-blog-{front,backend}/CLAUDE.md`
- **성격**: 오케스트레이터 레포 1개 + 독립 앱 레포 2개(front/backend). 각각 별도 git.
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

## bumang-consulting

- **정본 매니저**: `bumang-consulting/CLAUDE.md`
- **성격**: 코드 프로젝트가 **아니다.** 인생·커리어 상담 기록 레포. `sessions/YYYY-MM-DD-<슬러그>.md`로 세션별 append.
- **공개 범위**: GitHub **private**. 사적 맥락(연애·몸·돈·심리)의 **정본은 오직 여기** — public인 이 워크스페이스 레포(`memory/` 포함)엔 존재 포인터만 두고 내용은 절대 복제하지 않는다. 매니저 `.gitignore` 화이트리스트로 자동 제외됨.
- **스택/포트**: 해당 없음.
- **모멘텀**: 07-12 개설 + 첫 세션(인생 포트폴리오 정리) 기록. 이후 추가 세션 없음.
- **매니저 노트**: 상담 요청이 오면 이 레포의 **최근 세션 2–3개를 먼저 읽고 이어받는다**. 매번 처음부터 캐묻지 않기 위해 만든 구조.

## sql-dojo

- **정본 매니저**: `sql-dojo/CLAUDE.md` (루틴 프로토콜), 기획 `sql-dojo/PLANNING.md`
- **성격**: 코드 제품이 **아니다.** Claude 가 출제·채점·기록하는 **학습 레포**. 진입점은 루트 스킬 `/sql-daily`.
- **2026-11-29**: aloha-sql에서 갈라진 **학습 게임(SQL 듀오링고, Godot)의 이름이 `sql-dojo`가 됐다.** 엔진은 **Expo React Native**(같은 날, 스택 시그니처 안 — zentarot과 같은 쪽). **뼈대는 `sql-dojo/mobile/`**(Expo SDK 58 · expo-router · TS strict · pnpm hoisted · expo-sqlite). iOS·안드로이드 둘 다 출시, 위젯도 만든다. 영어·일본어·한국어. 사업 모델은 광고 + 1회 해금 또는 구독(미정). **내 서버 없음**(리그·친구·계정 없음) — 진행 기록은 안드로이드 자동 백업 · iCloud 키-값 저장소 · 수동 내보내기. 이 루틴과 게임의 관계(루틴을 게임으로 바꾸는지, 같이 두는지)는 열림. 루틴은 아직 한 번도 돌지 않았다(레포는 2026-11-29 첫 커밋과 함께 비공개 원격 `bu-mang/sql-dojo`를 만들었다).
- **목표**: ① SQLD 합격(응시 회차 미정, 11월 가정) ② 시험과 별개로 SQL 활용능력.
- **스택**: PostgreSQL 16 (Docker) · bash 채점기(결과셋 diff) · python3 숙련도(Leitner). 시험은 Oracle 문법이라 차이표를 이론 카드로 병행.
- **포트**: PostgreSQL 5434
- **루틴**: 아침 3문제(복습 1 · 신규 쿼리 1 · 이론 카드 1) 10~20분. 문제 은행은 세션 중 자라고, 오답·로그·숙련도가 파일로 쌓인다.
- **모멘텀**: 09-08 개설. 스타터 은행 21문제(전부 실행 검증). **첫 루틴 미실행.**
- **매니저 노트**: 워크스페이스에서 유일한 "루틴형" 프로젝트 — 모멘텀 판정 기준이 커밋이 아니라 **`progress/log.md` 의 최근 날짜**다. 3일 이상 비면 리마인더 자동화 검토(PLANNING "미정" 참조).

## aloha-sql

- **정본 매니저**: `aloha-sql/CLAUDE.md`, 기획 `aloha-sql/PLANNING.md`
- **게임 제목**: **알로하 SQL: 눌라 섬 워케이션** (레포 이름 `aloha-sql`, 2026-10-04에 `sql-office`에서 변경)
- **순서 (2026-11-29)**: 3번째. sql-dojo와 zentarot이 끝나면 다시 시작한다. 그동안 쉰다. 다시 열면 먼저 Godot·godot-sqlite 호환을 보고, SQL 없는 핵심 루프를 정한다([[2026-11-29-portfolio-next-aloha]]).
- **성격**: 포트폴리오 첫 **게임**. 6인 스타트업(직원 5명 + 플레이어)의 첫 데이터 분석가가 되어 팀원들의 데이터 요청을 SQL로 해결하는 게임. 가볍게 만드는 프로젝트. **2026-11-28 주안점을 학습 → 재미로** 옮겼다(재미의 중심은 캐릭터와의 유대와 성장, SQL은 수단). → **2026-11-29 둘로 나눴다**: 학습 게임(SQL 듀오링고)은 **`sql-dojo`**, 관계성·캐릭터 설정은 **"aloha 프로젝트"**. 이 레포에는 둘이 아직 섞여 있다(학습 게임의 코드 + aloha의 문서). 레포를 어떻게 나눌지는 열림([[2026-11-29-aloha-sql-split]]). **플랫폼은 2026-11-27부터 일단 데스크톱(맥·윈도우)**, 모바일은 미룸.
- **스택**: **Godot 4.7(기본판) · C++(GDExtension)을 자주 씀**(2026-11-17 Unity 6 · C# · UI Toolkit에서 바꿈) · 3D + 2D(데이브 더 다이버식 — 책상에 앉아서 보는 시점의 3D 사무실에 손그림 2D 캐릭터) · 내장 SQLite. 서버·계정 없음(전부 로컬). 플랫폼은 일단 데스크톱(맥·윈도우) — 10-04의 "모바일 세로 정본"을 11-27에 뒤집음. SQLite는 지금 godot-sqlite 4.9 플러그인.
- **포트**: 해당 없음.
- **스택 이탈**: 시그니처(NestJS·Next·TS·Drizzle·PostgreSQL)를 **하나도 안 쓴다 — 의도된 이탈.** 처음엔 "언젠가 큰 게임도 만들 것"이라는 학습 투자로 Unity를 골랐다가, 2026-11-17 Godot으로 바꿨다(결제가 있으면 Unity라는 규칙도 폐기). SQLite는 앱 내장용.
- **모멘텀**: **2026-11-27 유저가 Codex와 임시 화면을 만듦 — 노라 요청 1번까지 대사 → SQL → 결과 표 → 판정 → 반응이 글자로 돈다.** 같은 날 일단 데스크톱(맥·윈도우)으로 정하고 godot-sqlite 바이너리를 맥·윈도우용만 남김(318MB → 12MB). 알려진 문제: 0건 결과를 판정하지 않음, 이름이 같은 컬럼이 합쳐짐(JOIN) — 후자는 SQLite를 C++로 직접 감싸야 풀림. Codex 쪽에 Godot MCP 브리지가 붙어 있음. 2026-11-26 레포를 Godot 프로젝트로 옮김 — Unity 파일은 main에서 지웠고 마지막 Unity 상태는 태그 `unity-final`. 시드 SQL은 `data/db/`, 정리 시트는 `GODOT-NOTES.md`. 다음은 유저가 직접 하는 임시 화면 1단계(글자 한 줄). C++ 빌드 환경(SCons·godot-cpp)은 5단계 전에. (이하 Unity 시절 기록) 2026-11-17 엔진을 Godot으로 바꾸기로 함. 10-04 개설. ChatGPT 기획 대화를 `PLANNING.md`로 옮긴 상태. **Unity 프로젝트 생성됨**(Universal 3D, 6000.6.4f1, 모바일 빌드 모듈 없음). 공식 Unity CLI로 에디터 조작 가능. **2026-10-11 유저가 에디터에서 직접 장면에 `UI`(Panel Renderer)와 `Game` 오브젝트를 만들고 빈 `Main.uxml`을 연결했다. 게임 스크립트는 아직 없음.** 원격은 `bu-mang/aloha-sql`(비공개 — 2026-10-04에 옛 `image-bench-studio` 레포의 이름을 바꾸고 기록을 덮어씀). 수익화는 무료 체험 + 1회 해금(약 3,400원)으로 확정.
- **다음 할 일**: ① ~~Unity 프로젝트 생성~~(완료) ② vertical slice — NPC 한 명의 요청 → SQL 작성 → SQLite 실행 → 판정 → 반응 → 자동 저장 ③ ~~SQLite 바인딩~~ — `com.gilzoide.sqlite-net`로 확정, 에디터에서 검증 테스트 13개 통과(폰 검증은 미완). 시드 데이터(`Assets/StreamingAssets/Database/`, 가게 8·상품 20·회원 40·예약 150·부서 5·직원 6)는 작성·검증 완료. (직원 5명 — 웬델·티아고·노라·솔레이·모미. 2026-10-11 개편으로 소렌·이드리스 삭제, 플레이어 포함 초기 멤버 6명 확정. 첫 NPC는 MD·마케터·영업을 맡은 **노라**(스웨덴 고틀란드 출신 — 처음 이름은 나루), PM·디자이너는 **솔레이**. 요청 3개 확정) (지금 유효한 기획만 모은 `GAME-DESIGN.md`와 Unity 정리 시트 `UNITY-NOTES.md`가 생김) (**지금 하는 일: 낮은 완성도의 게임 화면 만들기** — 글자 띄우기 → 상자로 원경·동료·책상 배치 → 말풍선 대사 → 책상을 누르면 SQL 입력 모드 → 실행해 결과 표 → 노라의 요청 1번. 유저가 직접 만들며 Unity를 익히는 것이 우선이고, 화면 구도는 Papers, Please 모바일판을 참고한 책상 시점. UI는 UI Toolkit 하나로 — Unity 6.6에서는 `UIDocument` 대신 `PanelRenderer`) (테이블 6개 `shops·activities·users·bookings·departments·employees` 스키마는 확정 — 2026-10-11에 `members`를 `users`로 바꾸고 직원·부서를 더함) (게임 루프와 첫 주 요청 15개는 2026-10-11 확정 — 판정기는 유저의 Unity 숙련 뒤로 미룸) (배경·서비스는 **휴양지 눌라 섬(괌·하와이 모티브)의 액티비티 예약 중개 플랫폼 "부이"**로 확정 → **2026-11-29 회사 이름이 Dojo로 바뀜**, 목표는 섬의 각종 액티비티·예약·배달. sql-dojo와 같은 회사)
- **매니저 노트**: ① **범위 팽창이 이 기획의 기본 성향** — 기획 대화가 Steam 정본·회사 성장 시뮬까지 부풀었다가 유저가 되돌렸다. `PLANNING.md`의 "만들지 않는 것 목록"이 방어선. ② **sql-dojo가 콘텐츠 창고**가 될 수 있다(검증된 문제·오답 → 업무 요청). 단 SQLite엔 ROLLUP류가 없다. ③ ~~최대 미지수는 모바일 SQL 입력 UX~~ — 2026-11-27 데스크톱으로 바꾸며 사라졌다(실물 키보드). 대신 화면 방향과 판매 방식이 새로 열렸다. ④ 유저가 Claude와 Codex(GPT)를 함께 쓴다 — Codex가 만든 것은 문서(PLANNING)와 코드가 어긋나지 않는지 확인한다.
