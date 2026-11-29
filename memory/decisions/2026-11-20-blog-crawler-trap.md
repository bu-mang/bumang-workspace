---
name: 2026-11-20-blog-crawler-trap
description: bumang-blog 목록 필터 링크가 주소를 끝없이 만들어 내는 크롤러 함정 → 봇이 30분에 4.9만 건을 긁어 프론트가 멈춤. 엣지 규칙 2개 + 프론트 미들웨어(410/301) + 링크 키 제한으로 막음
metadata:
  type: decision
  scope: bumang-blog
  date: 2026-11-20
  status: 확정 (Cloudflare 규칙 적용, 프론트 49e4b2b 배포 — 둘 다 운영에서 확인 완료)
---

# 블로그 목록 크롤러 함정 — 엣지에서 주소 모양으로 막는다

## 사건

2026-11-20 밤에 www.bumang.xyz가 30~60초씩 걸리거나 502·504를 냈다. 같은 시각 API는 1초 안에 200을 줬다.

| 관찰 | 값 |
|---|---|
| nginx 최근 30분 요청 | 49,055건 (`/en/blog` 44,554 · `/ko/blog` 4,428) |
| 쿼리 모양 | `?tagIds=4&amp;tagIds=6&amp;type=dev` — 옛 키 + `&amp;`가 그대로 박힘 |
| UA | Chrome 146~154·Firefox가 고르게 섞임 (브라우저 흉내) |
| 프론트 컨테이너 | CPU 106%, 메모리 143/256MiB, 40분 전 재시작(`oom=false`) |
| 응답 | 거의 전부 499 (상대가 기다리다 끊음) |

## 원인

`useQueryParams.updateArrayQuery`가 태그 링크를 만들 때 **지금 주소의 쿼리를 통째로 복사한 뒤 태그를 덧붙였다.** 그래서 필터 페이지마다 새 조합 링크가 십여 개 생기고, 옛 키까지 따라붙어 주소 종류가 사실상 끝이 없었다. 주소가 매번 달라 Cloudflare 캐시(`DYNAMIC`)도 못 타고, 요청마다 SSR → 백엔드 → DB를 다 거쳤다. t4g.micro가 초당 27건의 SSR을 감당하지 못했다.

**11-19 sitemap 정상화는 계기가 아니었다.** 봇이 긁은 주소는 sitemap에 없고(필터 쿼리), 11-01 분류 개편 이전 키(`tagIds`·`groupId`)라 그 전부터 모아 둔 주소였다. DB 컨테이너가 19일 동안 479GB를 내보낸 것도 부하가 몇 주째였다는 뜻이다.

## 결정

1. **Cloudflare 커스텀 규칙 2개 (엣지, 주력)**
   - `Block blog crawler trap`: 블로그 호스트 + 쿼리에 `amp;` → **Block**
   - `Challenge blog list queries`: 블로그 호스트 + 목록 경로(`/ko/blog` `/en/blog` `/blog`) + 쿼리 있음 + `not cf.client.bot` → **Managed Challenge**
     → 2026-11-21 **옛 키 Block으로 교체**(실제 방문자에게 흰 확인 화면이 떠서): [[2026-11-21-blog-legacy-key-block]]
   - 결과: 봇 주소 403(0.4초), 쿼리 없는 목록·글 상세·API 200(약 1.3초)으로 회복. 실제 브라우저는 필터 주소에서 확인을 자동 통과.
2. **프론트 `49e4b2b` (뒷받침)**
   - `middleware.ts`: 목록 주소에 `amp;` 키 → 410, 옛 키 → 그 키를 뺀 주소로 301. 렌더링 전에 끊는다.
   - 필터 링크는 목록이 아는 키 6개(`group` `category` `tag` `type` `view` `pageIndex`)만 이어받고, 필터가 바뀌면 `pageIndex`를 지운다. 태그는 5개 상한.
   - 쿼리가 붙은 목록은 `noindex, nofollow`, `robots.txt`에서 `/ko/blog?` 등 크롤링 금지.

## 함정 (다음에 또 헷갈릴 지점)

- **필터 링크가 현재 쿼리를 통째로 복사하면 크롤러 함정이 된다.** 링크는 알려진 키만 이어받고, 필터를 바꾸면 페이지를 1로 되돌린다.
- **UA 차단 규칙(`Block bad bots`)은 이런 봇에 무력하다.** 진짜 브라우저 UA를 돌려 쓴다. **주소 모양**(`&amp;`, 옛 키)으로 판정해야 걸린다.
- **증상 판독**: API는 멀쩡한데 프론트만 느리고, 307 같은 가벼운 응답조차 30초 → 특정 페이지가 아니라 프로세스 전체가 포화. 61초 504는 nginx `proxy_read_timeout 60s`. 499는 클라이언트가 포기.
- **`oom=false`라고 메모리 문제가 아닌 건 아니다.** Node가 `--max-old-space-size` 힙 상한을 넘으면 스스로 죽고, Docker는 OOM으로 기록하지 않는다. 이번엔 메모리가 아니라 CPU(요청 수)가 원인이었다.
- **로그 grep 오탐**: "out of memory" 검색이 블로그 글 본문(Blai OOM 글의 previewText)에 걸렸다. 로그에 글 목록을 통째로 찍는 디버그 `console.log`가 남아 있어서다.
- **nginx에 `real_ip` 설정이 없어** 로그 IP가 전부 Cloudflare 주소다. 출처는 Cloudflare Security Events에서 봐야 한다.
- **Cloudflare 대시보드 경로가 바뀌었다**: WAF 메뉴가 없다. 도메인 → Security → **Security rules** → Create rule → Custom rules. 무료 플랜 커스텀 규칙 3/5 사용 중.
- **Chrome 프로필이 둘이다.** Claude 확장이 연결된 프로필과 Cloudflare·AWS에 로그인된 프로필이 다르면, 같은 주소를 열어도 로그인 화면이 뜬다. 창 2개를 AppleScript로 보면 구분된다.
- **SSH 진단은 자동 모드 권한 검사에서 막힌다.** 유저가 `!`로 읽기 전용 명령을 직접 돌리게 하는 게 빠르다.

## 출처 (2026-11-21 Cloudflare Security Analytics)

일별(09시 KST 기준) 요청 수. **평소 트래픽은 하루 1~2천 건이다.**

| 날짜 | 오리진까지 감 | Cloudflare가 응답 | 엣지에서 막힘 |
|---|---|---|---|
| 10-29 | 1.2천 | 410 | — |
| 11-02 | 1.2만 | — | 1천 |
| 11-13 | 4.2만 | 2.3천 | — |
| 11-17 | 6.3만 | — | 1.2천 |
| 11-18 | 8.6만 | — | 2천 |
| 11-19 | **38.6만** | 25.1만 | — |
| 11-20 | 27.5만 | 25.8만 | — |
| 11-21 (7.5시간) | **680** | — | **44.8만** |

- **11월 초부터 몇 주에 걸쳐 불어났다.** 11-01 분류 개편 직후부터 늘기 시작했는데 인과는 확인 못 함. 30일 최다 IP는 데이터센터 IP 하나(13.4만 건)로, 지금 봇과는 별개.
- **지금 봇은 가정용 회선 프록시망이다.** 24시간 최다 IP가 1,250건(0.15%), 상위 국가 방글라데시·인도네시아·태국·베트남·프랑스, 샘플 ASN은 가정용 ISP(예: AS12322 Free SAS). UA는 Chrome 153, Referer를 블로그로 위조, HTTP/2. → **ASN·IP·rate limit 규칙은 소용없다. 주소 모양 규칙이 맞다.**
- **봇은 챌린지를 못 푼다.** Managed Challenge 49.6만 건 중 통과(Bypassed) 407건. 오늘은 `&amp;` 없이 옛 키(`tagIds`)만 쓴다 → `amp;` Block 규칙은 171건, 챌린지 규칙이 다 막는다. 초당 15~20건, 08시경 재개 후 증가 중.
- **sitemap 수정(11-19 09:30 배포)과 시각이 겹치지만 원인은 아니다.** 시간 단위로 보면 배포 뒤 4시간 반은 시간당 1.2~2.3천 건으로 그대로였고, 14시 5.4천 → 15시 2.1만으로 뛰었다. 검색 엔진 크롤러(Verified Bot = Search Engine Crawler)는 72시간 동안 **211건**뿐 — sitemap이 늘린 건 이 정도다. 봇이 두드린 주소는 sitemap에 없고(쿼리 목록), 현재 페이지 어디에도 없는 11-01 이전 키라 sitemap에서 얻을 수 없다.
- **AI 크롤러 아님.** AI Crawl Control 식별 요청은 7일 6.8천 건(대부분 Claude-SearchBot)뿐.
- 무료 플랜도 Security Analytics 30일·상위 통계(IP·국가·브라우저)를 준다. ASN 집계는 없고, 샘플 이벤트를 펼치면 ASN이 보인다.

## 열린 항목

- **목록·글 상세 엣지 캐시**: 요청마다 SSR한다. 지금 봇은 챌린지가 다 막지만, 쿼리 없는 주소나 글 상세로 옮겨 오면 챌린지도 rate limit도 못 쓴다(가정용 프록시) → 그때의 유일한 방어. 걸림돌: `NEXT_LOCALE` 쿠키, 로그인 상태가 HTML에 들어감, RSC가 같은 주소.
- ~~**nginx `real_ip`**~~ → 백엔드 `801f170` 배포 (2026-11-21). nginx 버전 고정도 같이: [[2026-11-21-nginx-version-pin]].
- **Next 14.2.30 → 14.2.35**: 프론트 작업 트리에 준비됨(tsc·lint·build 통과), 배포 대기. 2026년 App Router DoS 공지는 15·16만 수정 목록에 있어, 장기적으로 메이저 업그레이드 검토.
- **디버그 `console.log` 정리**: 프론트 작업 트리에 준비됨(목록 컴포넌트가 렌더링마다 글 목록 전체를 찍던 게 진짜 출처), 배포 대기.

연결: [[2026-09-06-cloudflare-ssr-internal-route]] · [[2026-10-03-small-server-node-ops]] · [[2026-11-01-slug-label-id-roles]]
