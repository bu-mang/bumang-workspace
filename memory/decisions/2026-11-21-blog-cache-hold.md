---
name: 2026-11-21-blog-cache-hold
description: bumang-blog 목록·글 상세 HTML 캐시는 보류. 평소 트래픽이 하루 1~2천 건이고, 크롤러 함정 같은 "매번 다른 주소" 공격엔 주소별 캐시가 거의 안 걸린다. 할 때는 nginx proxy_cache(B안). 다시 꺼낼 조건을 정해 둠
metadata:
  type: decision
  scope: bumang-blog
  date: 2026-11-21
  status: 보류 (유저 동의)
---

# 목록 캐시 — 지금은 안 한다

## 결정

목록·글 상세·홈의 HTML 캐시를 **지금은 하지 않는다.**

## 이유

- **평소 트래픽이 아주 적다.** 하루 1~2천 건. 11-18에는 하루 8.6만 건(초당 1건)도 버텼다.
- **이번 장애에 캐시는 별 도움이 안 됐을 것.** 봇은 필터 조합마다 **새 주소**를 두드렸다. 주소별로 저장하는 캐시는 거의 안 걸린다. 장애를 끝낸 건 주소 모양 엣지 규칙([[2026-11-21-blog-legacy-key-block]]).
- **실수 비용이 크다.** 쿠키 조건을 틀리면 로그인 화면(Write 버튼·멤버 글)이 남에게 캐시돼 보인다. nginx 설정이 복잡해지면 nginx가 죽을 때 api·프론트가 같이 내려간다.

## 할 때의 설계 (B안: nginx `proxy_cache`)

Cloudflare 엣지 캐시(A안)보다 낫다고 본 이유: 무료 플랜은 헤더로 캐시 키를 나눌 수 없어 **HTML과 RSC가 같은 주소**인 문제를 못 푼다. nginx는 키에 `RSC`·`Next-Router-Prefetch` 헤더를 넣으면 된다. TTL을 자유롭게 정할 수 있고, 설정이 레포에 남는다.

- 대상: 익명 GET·200만. 목록(+쿼리)·글 상세·홈. `/admin`·`/blog/edit`·`/login` 제외.
- `accessToken`·`refreshToken` 쿠키가 있으면 `proxy_cache_bypass` + `proxy_no_cache`.
- `proxy_cache_lock`(같은 주소 동시 요청은 한 번만 렌더링), `proxy_cache_use_stale updating error timeout http_5xx`(Next가 죽어도 저장본).
- `X-Cache-Status` 헤더로 검증. 배포 전에 로컬 Docker에서 "쿠키 있음 → BYPASS, 없음 → HIT" 확인.
- 조회수는 브라우저가 `POST /posts/:id/view`로 올리므로 HTML 캐시와 무관하다.
- TTL 후보: 몰림 대응만이면 1분.

## 다시 꺼낼 조건

- 주소 모양으로 못 막는 트래픽 때문에 Security Analytics의 "Served by origin"이 계속 높을 때
- 글이 퍼져서 실제로 사이트가 느려졌을 때
- 인증 표시를 클라이언트로 옮기는 리팩터링 때(그땐 Next ISR이 더 깔끔)

## 열린 항목 (유저가 이번엔 안 하기로 함)

- **CPU 경보**: 3주간 트래픽이 50배가 되는 동안 몰랐던 게 진짜 문제였다. CloudWatch 경보 1개(EC2 기본 지표 `CPUUtilization`, 평균·5분, >50% 3/3) + SNS 메일 — 무료 한도(경보 10개·메일 1,000통) 안. **세부 모니터링(1분)·Logs·대시보드 4개 이상은 유료.**
- **t4g 크레딧 모드 확인**: unlimited면 기준선(t4g.micro 10%)을 넘긴 만큼 요금이 붙는다. 봇이 몇 주간 CPU를 올렸으니 11월 청구서에 "CPU Credits"가 있을 수 있다. 앞서 vmstat `st=0`으로 "크레딧 소진 아님"이라 한 판단은 unlimited 모드에선 근거가 안 된다(소진돼도 느려지지 않고 과금).

연결: [[2026-11-20-blog-crawler-trap]] · [[2026-11-21-blog-legacy-key-block]]
