# 의사결정 인덱스

**세션에서 항상 읽는 건 이 파일뿐이다.** 각 결정의 본문은 필요할 때만 연다 — 한 줄 요약으로 "그런 결정이 있었다"까지는 여기서 알 수 있고, 그 이상이 필요하면 그때 해당 파일을 읽거나 `grep -r <키워드> memory/decisions/`로 찾는다.

포맷: **1결정 = 1파일** (`YYYY-MM-DD-<slug>.md`). 구조 결정의 근거는 [[2026-07-26-memory-sharding]].

---

## 🔴 열린 항목

- [2026-07-26-aws-account-hygiene](2026-07-26-aws-account-hygiene.md) — ~~[보안] 블로그 오리진 IP가 public 레포 README에 노출~~ → **2026-10-03 오리진 80·443을 Cloudflare 대역만 허용해 실질 위험은 닫힘**(IP를 알아도 직접 접속 불가, SSH는 키 전용). README 플레이스홀더 교체는 선택. 그 외 실제 청구액 확인 · 예산 알림 · 타 리전 점검 · EB 잔여 정리(S3 버킷) · Glue 잔재. Route 53 `bumang.xyz` 영역은 2026-11-20 삭제
- [2026-07-26-docker-log-rotation](2026-07-26-docker-log-rotation.md) — **ant-index에 Docker 로그 로테이션 걸렸는지 점검 필요.** 서버 전역 `/etc/docker/daemon.json` 기본 로테이션도 확인. (zentarot는 미배포라 후순위)

## 크로스프로젝트 결정 (최신순)

- [2026-12-20-specialist-workflows](2026-12-20-specialist-workflows.md) — 공용 3개와 전문 스킬 6개 추가.
- [2026-12-20-team-specialties](2026-12-20-team-specialties.md) — 모바일·AI·게임 기획을 신설하고 다빈치·미사토·로렌스의 담당 범위를 확장.
- [2026-12-20-homura](2026-12-20-homura.md) — 호무라의 회고·장기 목표 정합성 역할과 두 전용 스킬.
- [2026-12-20-local-workflow](2026-12-20-local-workflow.md) — 로컬 검증과 자동 인계 훅.
- [2026-12-20-shared-skills](2026-12-20-shared-skills.md) — 공용 스킬 10개와 로컬 인계 방식.
- [2026-12-20-agent-permissions](2026-12-20-agent-permissions.md) — 작업 범위별 편집과 로컬 검사 권한 배분.
- [2026-12-20-agent-roster](2026-12-20-agent-roster.md) — **현행 14명**. 제품 조사 로렌스, 제품 전략 미사토, 서비스 기획 루루슈, 인프라 루리. [전체 역할표](../../README.md#에이전트-14명)
- [2026-12-20-agent-standards](2026-12-20-agent-standards.md) — 기존 에이전트 4명의 업무 판단·완료 검사·피드백·성과 평가 기준을 정의했다.
- [2026-12-20-ruri](2026-12-20-ruri.md) — 대체됨. 당시 제품 조사원 이름 변경 이력은 보존하며 현행 배정은 위 역할표를 따른다.

- [2026-12-14-blog-docs-repo](2026-12-14-blog-docs-repo.md) — **블로그 오케스트레이터 레포 → `bumang-blog-docs`**, 글 원고와 기획 노트만. 스킬 · 훅은 워크스페이스에만. 함정: 레포 이름 `bumang-blog`는 프론트의 옛 이름이고 서버가 아직 쓰니 다시 쓰지 않는다
- [2026-12-13-vocab-html-doc-skills](2026-12-13-vocab-html-doc-skills.md) — **개인 단어장은 앱 대신 스킬 `/vocab`으로 시작**(기록은 비공개 `sob-vault/vocab/`, 원문 저장 안 함, 읽기는 사전 확인), **HTML 정리는 범용 `/html-doc` 하나**(원본은 md)
- [2026-12-13-sob-db-domain](2026-12-13-sob-db-domain.md) — **SoB 운영 DB는 블로그 PostgreSQL을 같이 쓴다**(데이터베이스·역할만 따로), API 주소는 **`sob.bumang.xyz`**. 함정: 블로그 PG를 15 → 19로 올려야 함(태그만 바꾸면 DB가 안 뜸 — 덤프 · 복원) · DB 컨테이너 한도 100MB · 블로그 DB를 건드리면 SoB도 영향
- [2026-12-08-design-md-skill](2026-12-08-design-md-skill.md) — **화면 디자인은 프로젝트마다 `DESIGN.md` 한 장으로.** [awesome-design-md](https://github.com/VoltAgent/awesome-design-md)(브랜드 134곳 분석, MIT)를 `~/.local/share/`에 받아 두고 루트 스킬 **`/design-md`**로 쓴다 — 후보를 견줘 고르고 우리 것으로 고쳐 쓴다. 함정: 흉내 금지(이름 · 로고 · 주 색) · 브랜드 전용 글꼴 라이선스 · 한글 글꼴은 따로 · 원본 통째 복사 금지
- [2026-12-12-chess-coach-mcp](2026-12-12-chess-coach-mcp.md) — **체스 공부(1450→1800)는 기성 MCP `chess-coach-mcp` 0.1.1로.** Stockfish가 판정, LLM은 설명만. 개인 설정 user 범위에 등록. 함정: **`uvx --with 'mcp<2'`로 고정 안 하면 안 뜸** · 모티프 태그는 휴리스틱이라 참고만 · 직접 만들기는 써 본 뒤
- [2026-12-07-private-personal-config](2026-12-07-private-personal-config.md) — **bumang-workspace 안에서 연 세션은 전부 개인 설정(`~/.claude-personal`)·개인 계정으로**(`.envrc` + direnv). SoB MCP를 지휘소에서도 쓰려고 · 12-08 figma · eli5 플러그인, ego-browser · vercel-react 스킬, ego 가드 훅 옮김 · 시안 대조 스킬은 회사 흔적 빼고 루트로 · MCP는 개인 설정에만 등록(회사 `~/.claude`엔 없음). 함정: 터미널에서 켤 때만 · 권한 모드 auto·모델은 개인 설정에 없음(유저가 직접) · 지난 세션 기록은 `~/.claude`에 남음
- [2026-12-03-sob-build-now](2026-12-03-sob-build-now.md) — **SoB를 지금 🔥로 만든다**(sql-dojo의 🔥를 넘겨받음). 코드 레포 **`sources-of-bumang`**. 동기화는 자동 주 1회 + 명시적 요청, 휴대폰의 링크·영상은 바로 · 레포는 공개 · DB 자리, 도메인은 [[2026-12-13-sob-db-domain]]
- [2026-12-03-sob-vault-rename](2026-12-03-sob-vault-rename.md) — **bumang-consulting → sob-vault**(GitHub·로컬 폴더·세션 기록 폴더·살아 있는 문서). SoB의 맥 쪽 상류 보관소. 지난 기록 속 옛 이름은 그대로
- [2026-12-03-sob-local-upstream](2026-12-03-sob-local-upstream.md) — **SoB 정본은 로컬 파일(상류), DB는 하류.** 기기마다 파일로 쌓고 주기적으로 DB에 적재(유저). 같은 날의 "DB 정본" 안을 뒤집음 · 기기마다 공통 형태(zod 적재 규약)로 DB에 바로 — 맥을 거치지 않음 · 따라오는 것: 항목 id, 고쳐 쓰는 문서는 한 곳에서만, DB 백업은 따로
- [2026-12-03-sob](2026-12-03-sob.md) — **SoB(Source of Bumang)**: 삶의 맥락(목표·영감·돌아보기·일기)을 쌓는 자체 DB를 EC2에 두고 창구 넷(Claude Code·휴대폰 앱·맥 앱·블로그)으로 CRUD. 남의 앱에 쌓지 않는다 · 열림: 코드 자리, 포트폴리오 순서, 공개 여부
- [2026-12-01-pccp-cpp](2026-12-01-pccp-cpp.md) — **PCCP는 C++로 본다**(2026-12-01 유저: "C++로 할거야"). 2027년 상반기, 목표 Lv.3+(권장 Lv.4). C → C++ 커리큘럼과 한 줄로 간다 · 함정: 커리큘럼에 문제 풀이 단계가 아직 없다
- [2026-11-30-zentarot-server-spring](2026-11-30-zentarot-server-spring.md) — **zentarot 서버는 Kotlin + Spring Boot로, 2027년 하반기**(sql-dojo는 2027년 상반기). 11-29 "일단 Node"를 뒤집음 · **스택 시그니처 이탈**(의도됨). 함정: zod 공유 스키마를 서버가 못 씀(OpenAPI로) · 모노레포에 Gradle · allopen·noarg · JVM 메모리(t4g.micro 빠듯)
- [2026-11-29-personal-agents](2026-11-29-personal-agents.md) — **최초 등록 당시 4명**(이름은 현행 역할표 참고): **미사토** `misato`(제품 조사 → `<프로젝트>/research/`) · **파츄리** `patchouli`(문서 관리 — 어긋남 목록, 읽기만) · **헤밍웨이** `hemingway`(`write-blog-post` 규칙으로 블로그 초안) · **잔** `jeanne`(커리어·이직 조사 → **비공개 `bumang-consulting/career/`에만**). 넷 다 커밋·결정 기록 안 함. **이름을 안 불러도 맡기는 기준은 루트 `CLAUDE.md`에**(Claude Code 기본 지시는 "부를 때만"). 함정: 정의 파일은 공개 레포 · consulting의 개인 설정 분리를 거치지 않음 · 새 세션에서 뜰 수 있음
- [2026-11-29-personal-tools-at-root](2026-11-29-personal-tools-at-root.md) — **개인 스킬·훅·에이전트는 전부 루트 `.claude/`에.** 블로그의 `write-blog-post`·`segment-draft`(대상을 `bumang-blog/drafts/`로 좁힘)·push 가드(`guard-push.js`로 넓힘)를 루트로 올림 · **`deploy-bumang`은 없애고 "프론트·백엔드 push = 운영 배포"를 `commit-push`·`push-repo`에 합침** · `ant-index`의 `frontend.md`는 머리말 없는 사양서라 `docs/`로. 이유: 스킬·훅은 세션을 연 폴더 기준이라 지휘소에서 안 보였다. **헌법([[2026-07-06-thin-lens-boundary]]) 1·2항을 뒤집음.** 함정: **루트 레포는 공개** · `bumang-blog/` 안에서 연 세션엔 안 보임 · 백엔드는 파일 하나짜리 커밋도 배포가 돈다
- [2026-11-29-portfolio-next-aloha](2026-11-29-portfolio-next-aloha.md) — **zentarot 다음은 aloha.** 순서: **sql-dojo → zentarot → aloha → 포토카드**(포토카드 4번째는 Claude가 읽은 것). aloha는 두 프로젝트 동안 쉰다. 함정(확인 전): 세계의 정본은 aloha인데 세계를 키우는 건 sql-dojo — 바뀐 설정을 aloha에도 적을 것 · 쉬는 동안 Godot·godot-sqlite 버전 · SQL 없는 핵심 루프 미정 · 판매 방식 흔들림 · 키보드 테스트 파일 정리 남음 · "끝"의 기준 없음
- [2026-11-29-portfolio-next-photocard](2026-11-29-portfolio-next-photocard.md) — **zentarot 다음은 '포토카드' 만들기 앱.** 순서: **sql-dojo → zentarot → 포토카드** → **같은 날 aloha가 zentarot 다음에 들어와 4번째로 밀림.** 아직 폴더 없음. 넘어갈 자산: zentarot의 카드 렌더링(Skia, 뒤집기·기울이기 → 홀로그램 효과), sql-dojo의 위젯·결제·다국어. 함정(확인 전): 서버 여부가 모양을 가름 · 나누기를 넣으면 사용자 생성 콘텐츠 규칙·초상권 · 인쇄 크기 · ~~aloha가 순서에 없음~~(같은 날 정함)
- [2026-11-29-portfolio-next-zentarot](2026-11-29-portfolio-next-zentarot.md) — **sql-dojo가 끝나면 zentarot을 다시 시작한다. zentarot은 서버를 둔다**(이미 `apps/api` NestJS가 있음 — 실제 배포·운영의 뜻. sql-dojo는 서버 없음). 넘어갈 자산: 위젯·광고·결제·iCloud 등 네이티브 경험, 다국어, 스토어 절차. 함정: **Expo SDK 56 → 58 단계 업그레이드** · 계정이 생기면 앱 안 계정 삭제·Apple 로그인·개인정보처리방침 · 배포 위치(블로그 t4g.micro는 빠듯) · "끝"의 기준 없음
- [2026-11-20-blog-crawler-trap](2026-11-20-blog-crawler-trap.md) — bumang-blog 목록 필터 링크가 현재 쿼리를 통째로 복사해 **주소가 끝없이 늘어나는 크롤러 함정** → 봇이 30분에 4.9만 건 긁어 프론트 멈춤. **Cloudflare 커스텀 규칙**(쿼리에 `amp;` → Block, 쿼리 붙은 목록 → Managed Challenge) + 프론트 미들웨어 410/301 + 링크 키 6개 제한. 함정: **UA 차단은 브라우저 흉내 봇에 무력 — 주소 모양으로 판정** · API 정상인데 307도 30초면 프로세스 포화 · `oom=false`여도 Node 힙 상한으로 죽을 수 있음 · sitemap 정상화는 계기 아님 · Cloudflare 경로는 Security → Security rules · Chrome 프로필 둘(확장 연결 ≠ 로그인) · **출처는 가정용 회선 프록시망**(최다 IP 0.15%, ASN·rate limit 무력), 챌린지 통과 407/49.6만 · 평소 트래픽 하루 1~2천 건 · 열린 항목: 목록·상세 엣지 캐시, Next 14.2.35·로그 정리(작업 트리, 배포 대기)
- [2026-11-21-blog-cache-hold](2026-11-21-blog-cache-hold.md) — bumang-blog HTML 캐시 **보류**: 평소 하루 1~2천 건 · 크롤러 함정(매번 새 주소)엔 주소별 캐시가 거의 안 걸림 · 로그인 화면 유출 위험. 할 땐 **nginx `proxy_cache`**(RSC 헤더를 키에, 인증 쿠키면 우회, use_stale). 열린 항목: **CPU 경보**(무료 한도 안, 유저가 이번엔 보류) · **t4g unlimited 크레딧 과금 여부 확인**
- [2026-11-21-blog-legacy-key-block](2026-11-21-blog-legacy-key-block.md) — bumang-blog Cloudflare 규칙 3: 쿼리 붙은 목록 **Managed Challenge → 옛 키(`tagIds`·`groupId`·`categoryId`) Block**. 이유: 챌린지가 실제 방문자에게 흰 "보안 확인" 화면(Dev 탭 클릭으로 확인), 목록 안 이동이 거의 다 쿼리 주소, RSC fetch는 챌린지 못 품 · 봇 샘플 20/20이 옛 키 포함. 함정: **봇은 새 키도 섞음 → 새 키 전용 주소로 옮기면 못 막음**(되돌리기 또는 엣지 캐시) · 이벤트 Referer는 호스트만
- [2026-11-21-nginx-version-pin](2026-11-21-nginx-version-pin.md) — bumang-blog nginx `nginx:alpine` → **`nginx:1.31.9-alpine` 고정**, 배포 때 `docker restart` → **`up -d --no-deps --force-recreate nginx`**. 함정: **restart는 새 이미지를 안 받아 몇 달째 1.31.2에 멈춰 있었음**(2026-11 HTTP/2 CVE 미패치) · 밖에선 버전 확인 불가(Cloudflare가 Server 헤더 교체) · **curl 헬스체크는 브라우저 UA로**(기본 UA는 `Block bad bots`에 403)
- [2026-11-29-algorithms-hobby](2026-11-29-algorithms-hobby.md) — **C/C++ 알고리즘 공부(`algorithms/`)는 포트폴리오 순서 밖에서 계속 들고 가는 취미.** CS 지식이 쌓이는 통로(유저). 같은 날 비공개 레포로 만듦, 목표 **PCCP Lv.3+(권장 Lv.4)**. 함정: 커리큘럼은 자료구조 구현이라 PCCP형 문제 풀이는 아직 없다
- [2026-11-29-aloha-sql-split](2026-11-29-aloha-sql-split.md) — **aloha-sql을 둘로: 학습 게임(SQL 듀오링고 — 캐릭터는 가볍게, 호감도 없음, 계속 학습, 개발 경험용, **모바일, Expo React Native**, Rive 안 씀, 회사 콘셉트 — 회사 이름 **Dojo**, aloha 인물은 가져오되 서사 없음)은 새 프로젝트 `sql-dojo`, 관계성·캐릭터 설정은 "aloha 프로젝트"(aloha-sql 레포가 aloha의 것).** 이유: 관계 시스템이 붙어 미연시처럼 됐다 · SQL 학습자의 동기와 부딪힌다 · 유저가 정말 원하는 건 관계 쪽. 함정: **이름이 기존 sql-dojo(아침 루틴, 커밋 없음)와 겹침** · PostgreSQL ↔ SQLite · aloha-sql 레포에 코드와 aloha 문서가 섞여 있음 · 동시에 둘 만들지 않기 · 모바일이라 폰 SQL 입력 문제가 돌아옴 · **회사(부이 → Dojo로 개명)·섬·인물을 두 프로젝트가 공유 — 정본은 aloha(안)**
- [2026-11-28-aloha-sql-fun-first](2026-11-28-aloha-sql-fun-first.md) — **aloha-sql 주안점을 학습("잘했다 잘했다") → 재미로.** 첫걸음은 동료별 **유대**(0~100, 처음 35, 경계 20·50·80·90, 구간마다 대사·표정·이벤트). 함정: 학습 전제의 결정(실패 불이익 없음·가까움 안 깎임·나쁜 엔딩 없음 등)은 하나씩 다시 정한다 · 재미를 시스템 추가로 풀면 범위가 부푼다 · → 11-29 둘로 나뉨([[2026-11-29-aloha-sql-split]])
- [2026-11-27-aloha-sql-desktop](2026-11-27-aloha-sql-desktop.md) — **aloha-sql 플랫폼을 모바일 → 일단 데스크톱(맥·윈도우)**, 모바일은 미룸. 최대 미지수(폰 SQL 입력)가 사라짐. 함정: 세로 기준 설계와 "3,400원 해금"(앱스토어 전제)이 흔들림 — 판매 방식 미정(화면 방향은 같은 날 16:9로 닫힘)
- [2026-11-17-aloha-sql-godot](2026-11-17-aloha-sql-godot.md) — **aloha-sql 엔진을 Unity → Godot**(기본판, C++은 GDExtension으로 자주 씀). **"결제가 있으면 Unity" 규칙 폐기**("그 공식 없애"), 1회 해금은 유지. 함정: **iOS 결제는 공식 플러그인이 없다**(서드파티 godot-iap 1.0 베타, 안드로이드는 공식 GodotGooglePlayBilling) — 결제 붙일 때 재확인 · 레포는 2026-11-26에 옮김(Unity는 태그 `unity-final`)
- [2026-11-01-slug-label-id-roles](2026-11-01-slug-label-id-roles.md) — 분류(그룹·카테고리·태그)는 **관계 = 정수 id / 주소·코드 판정 = slug / 화면 이름 = label**. 콘텐츠 본체 주소(`/blog/116`)는 id 유지. 함정: 한글 이름은 slug backfill이 비어 `<접두어>-<id>` · 생성 때 한글 이름만 오면 400으로 slug 요구 · TypeORM unique 제약 이름을 기본 규칙과 맞출 것 · 운영 일회성 SQL은 로컬 리허설 후 COMMIT은 사람이 · 리허설 fixture가 시퀀스를 맞춰 두면 운영의 뒤처진 시퀀스를 못 잡음(INSERT 전 `setval`) · 운영 스크립트 직전 `ROLLBACK;`. bumang-blog 분류 개편(29→16)에서 나옴, 2026-11-01 운영 반영
- [2026-10-11-engine-choice-payment-rule](2026-10-11-engine-choice-payment-rule.md) — **[폐기 2026-11-17 → Godot]** 게임 엔진 선택 규칙: **인앱결제·광고가 들어가면 Unity, 완전히 없을 때만 Godot.** aloha-sql 엔진 재검토 결과 Unity 유지("결제 붙이는 게 무섭다"). 함정: **유저의 취향 자체는 Godot 쪽**("GUI에 예속되지 않고 코드로 명시적으로") — 결제 없는 게임이면 Godot을 먼저 권할 것 · Godot 결제·광고 플러그인 현황은 미조사라 다음 적용 때 재확인
- [2026-10-04-sql-game-unity](2026-10-04-sql-game-unity.md) — **[엔진은 2026-11-17 Godot으로, 플랫폼은 2026-11-27 데스크톱으로 뒤집힘]** SQL 학습 게임(6인 스타트업의 첫 데이터 분석가가 팀 요청을 SQL로 쳐냄 — 처음엔 8인, 2026-10-11에 줄임)을 **Unity 6 + C# + UI Toolkit + 내장 SQLite**로 가볍게. 모바일 세로 정본, 서버 없음, Steam은 보류. **스택 시그니처 이탈은 의도된 것** — Unity는 이 게임이 아니라 "나중에 큰 게임" 때문. 함정: **범위 팽창이 기본 성향**(대화 중 Steam 정본까지 부풀었다 되돌림) · SQLite엔 ROLLUP 없음(sql-dojo 문제 일부는 못 옮김) · 모바일 SQL 입력 UX가 최대 미지수. 레포 **`aloha-sql`**(게임 제목 "알로하 SQL: 눌라 섬 워케이션", 처음 이름 sql-office), 기획 정본은 `aloha-sql/PLANNING.md`(수익화·배경·섬 이름 등 이후 결정은 전부 그쪽)
- [2026-10-03-small-server-node-ops](2026-10-03-small-server-node-ops.md) — 작은 EC2에서 Node 컨테이너 운영 규칙: 힙 상한은 `command`에(마이그레이션이 물려받지 않게), 진단 리포트는 **`--report-exclude-env` 필수**, 코어 덤프는 기록만, 로그는 호스트 마운트, 마이그레이션은 빌드된 JS(ts-node는 256MB 꽉 참), Next standalone엔 **sharp 필수**(없으면 원본을 조용히 내보냄). 함정: **한도 붙은 컨테이너 안에서 진단 node 금지**(본체를 죽임). **Amazon Linux 2023은 `--releasever=latest` 없이는 보안 패치가 안 들어옴** → 월 1회 systemd 타이머로 업데이트·재부팅. bumang-blog t4g.micro 전환의 근거
- [2026-09-08-sql-dojo-routine](2026-09-08-sql-dojo-routine.md) — **[2026-11-30 SQLD 합격, 매일 루틴은 그만둠 — 연습은 생각날 때]** 학습 루틴(SQLD)도 **하위 레포 + 루트 스킬(`/sql-daily`)** 패턴. 실행 엔진 PostgreSQL 5434(SQLite 는 ROLLUP 없음). 함정: 이 레포 모멘텀은 커밋이 아니라 `progress/log.md` 날짜로 판정
- [2026-09-06-cloudflare-ssr-internal-route](2026-09-06-cloudflare-ssr-internal-route.md) — Cloudflare 뒤 SSR은 백엔드를 **내부 주소로 직행**(공개 도메인 재통과 금지). **`cf-connecting-ip`를 달고 Cloudflare를 다시 지나면 값 무관 403(error 1000)** → bumang-blog 글 상세 SSR 전면 장애. 서버용 내부 URL과 브라우저용 공개 URL 분리. 함정: fetch 실패 body 이중 읽기가 status를 덮어 "영원한 로딩"으로 위장
- [2026-07-26-aws-account-hygiene](2026-07-26-aws-account-hygiene.md) — 2024년 EB 잔재(`Bumang-ket-env`) 정리. **관리형 서비스는 인스턴스가 아니라 부모(EB 환경·ASG)를 지운다** — 인스턴스만 종료하면 계속 부활. `-env` 접미사가 EB 힌트. 블로그 오리진은 Cloudflare 뒤라 DNS로 못 찾고 인증서·Host 헤더·인스턴스 타입(t4g.small vs t2.micro)으로 식별. **블로그는 이 계정에 없다** — 장애 대응 시 엉뚱한 계정에서 헤맬 위험(2026-11-20 확정: 커밋 이메일 계정 = 실험 계정, 블로그는 다른 이메일 계정). 공인 IPv4는 2024-02부터 유료. 함정: **Route 53 호스팅 영역은 쿼리 0건이어도 월 $0.50 고정** — 네임서버를 Cloudflare로 옮긴 뒤 남은 `bumang.xyz` 영역이 매달 청구되고 있었음
- [2026-07-26-memory-sharding](2026-07-26-memory-sharding.md) — 결정 로그를 monolith에서 인덱스+1결정1파일로 분해. 압축(요약)이 아니라 계층화 — 총량과 상시 로드량을 분리해 로드량을 상수로 고정. 아카이브 트리거 = 인덱스 300줄
- [2026-07-26-docker-log-rotation](2026-07-26-docker-log-rotation.md) — Docker Compose 개인 프로젝트는 전 서비스 로그 로테이션 필수. bumang-blog 502의 진범은 로테이션 없는 json-file 로그 7.6G. 함정 2개: `expose`만 된 포트는 `curl localhost:4001`이 정상적으로 실패 / Actions는 `app`만 재생성이라 배포 후 전체 `up -d` 필요
- [2026-07-12-plugin-optout-per-repo](2026-07-12-plugin-optout-per-repo.md) — 회사 플러그인 차단은 레포별 `false` 유지, 전역 반전안 기각(회사 repo에서 켜는 걸 잊는 쪽이 더 위험). cpf엔 대화록 업로드 Stop 훅이 있어 실질 방어선
- [2026-07-11-planning-first](2026-07-11-planning-first.md) — "코드 제로투원" 버리고 기획 구체화 우선. 기획 정본은 각 repo `PLANNING.md`, 실행은 repo `CLAUDE.md`, 크로스프로젝트만 여기
- [2026-07-11-workbook-disable](2026-07-11-workbook-disable.md) — workbook 플러그인을 개인 레포 4곳 전부에서 `false`. 설정은 상위로 캐스케이드 안 되므로 중첩 repo도 각각 필요
- [2026-07-06-thin-lens-boundary](2026-07-06-thin-lens-boundary.md) — **이 워크스페이스의 헌법.** (**1·2항 "스킬·훅은 제자리, 작업은 도구가 사는 곳에서"는 2026-11-29 뒤집힘** → [[2026-11-29-personal-tools-at-root]]) 매니저는 얇은 고고도 렌즈, 정본은 현장, 미러링 안 함. 스킬·훅은 cwd-scoped라 작업축/맥락축 분리. 자동화는 "3번 쌓이면" 규칙
- [2026-07-06-workspace-git-repo](2026-07-06-workspace-git-repo.md) — 루트를 독립 repo `bu-mang/bumang-workspace`(**PUBLIC**)로. `.gitignore` 화이트리스트로 하위 레포 자동 제외. 로컬 경로는 여전히 `~/Work/private`(하드코딩 14곳)
- [2026-07-06-github-multi-account](2026-07-06-github-multi-account.md) — 개인 레포 push는 계정 전환 필수(회사 `GITHUB_TOKEN`이 gh 키링보다 우선 → 403). `push-personal.sh` 경유. 함정: 토큰 있으면 `gh auth switch`가 no-op
- [2026-07-05-visible-memory](2026-07-05-visible-memory.md) — 루트를 지휘소로, 장기기억은 보이는 `memory/`가 정본. 네이티브 메모리는 포인터로 격하

## 프로젝트별 (포인터 — 정본은 각 repo의 `PLANNING.md`)

- [bumang-blog](bumang-blog.md) — 정본 `bumang-blog/PLANNING.md`. 스택 시그니처에서 유일하게 이탈(TypeORM)
- [ant-index](ant-index.md) — 정본 `ant-index/PLANNING.md`. 유일하게 LLM을 제품에 내장
- [zentarot](zentarot.md) — 정본 `zentarot/PLANNING.md`. `packages/shared` zod 패턴이 이식 가치 최고
- [sql-dojo](sql-dojo.md) — 정본 `sql-dojo/PLANNING.md`. ~~유일한 학습 루틴형 프로젝트~~ → 11-30 SQLD 합격 뒤 루틴형이 아님(게임 + 생각날 때 연습), 진입점 `/sql-daily`
- [aloha-sql](aloha-sql.md) — 정본 `aloha-sql/PLANNING.md`. aloha(관계 기반 게임), 쉼 — zentarot 다음

## 규칙으로 승격됨 (본문 없음 — `CLAUDE.md`가 정본)

- **스택 시그니처** (NestJS · PostgreSQL+Drizzle · Next/Expo · zod · TS strict · 한국어 · Conventional Commits) → `CLAUDE.md` "스택 시그니처". 이탈 주시: bumang-blog만 TypeORM
- **포트 레지스트리** (ant-index 5433/3333 · bumang-blog 4000/4001 · zentarot 30000/35432 · sql-dojo 5434) → `CLAUDE.md` "포트 레지스트리"

## 아카이브

없음. (트리거: 이 인덱스가 **300줄**을 넘으면 오래된 확정 결정을 `archive/YYYY-H{1,2}/`로 강등하고 여기엔 `"N건 — grep으로 조회"` 한 줄로 접는다.)

---

## 운영 규칙

- **새 결정 = 새 파일 + 인덱스 한 줄.** 기존 파일에 append하지 않는다(그게 monolith로 돌아가는 길).
- 파일명은 `YYYY-MM-DD-<slug>.md`, slug은 영문 kebab-case.
- 본문은 **결정 / 이유 / 상태**를 반드시 포함. 이유 없는 결정은 나중에 못 쓴다.
- 결정이 바뀌면 **파일을 지우지 말고** frontmatter `status`를 갱신(`확정`→`폐기`)하고 새 파일에서 `[[이전결정]]`으로 연결.
- 반복되는 결정이 규칙으로 굳으면 `CLAUDE.md`로 **승격**하고 여기엔 포인터만 남긴다.
- 인덱스 한 줄에는 **결론과 핵심 함정**까지 담는다 — 본문을 안 열고도 판단할 수 있어야 인덱스가 제 역할을 한다.
