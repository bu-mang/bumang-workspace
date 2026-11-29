---
name: 2026-11-21-blog-legacy-key-block
description: bumang-blog Cloudflare 규칙 3을 "쿼리 붙은 목록 → Managed Challenge"에서 "옛 키(tagIds·groupId·categoryId) → Block"으로 바꿈. 챌린지가 실제 방문자에게 흰 확인 화면을 띄워서. 봇 샘플 20/20이 옛 키를 포함
metadata:
  type: decision
  scope: bumang-blog
  date: 2026-11-21
  status: 확정 (Cloudflare 적용, curl로 403/200 확인, 교체 후 엣지 차단 분당 약 1.2천 건 유지·오리진 증가 없음 — 17:00~17:06 관찰)
---

# 목록 챌린지 → 옛 키 차단

## 결정

Cloudflare 커스텀 규칙 3을 바꿨다.

| | 전 | 후 |
|---|---|---|
| 이름 | `Challenge blog list queries` | `Block legacy blog list keys` |
| 조건 | 블로그 호스트 + 목록 경로 + 쿼리 있음 + `not cf.client.bot` | 블로그 호스트 + 쿼리에 `tagIds=`·`groupId=`·`categoryId=` 중 하나 + `not cf.client.bot` |
| 동작 | Managed Challenge | **Block** |

## 이유

- **챌린지가 실제 방문자에게 보였다.** 사이드바 Dev 탭을 누르자 블로그(검은 화면)가 흰 Cloudflare "보안 확인 수행 중" 화면으로 2~3초 바뀌었다(2026-11-21 Chrome으로 직접 확인). 30분(Challenge Passage)마다 반복.
- **목록 안의 이동은 거의 다 쿼리 주소다.** All·Dev·Life 탭(`?type=`, All도 쿼리), 그룹·카테고리, 태그 칩, 페이지 번호, 보기 전환. 그래서 "필터 쓰는 사람만"이 아니라 목록을 둘러보는 사람 대부분이 걸렸다.
- **사이트 안 이동(RSC fetch)은 챌린지를 못 푼다** → Next가 일반 페이지 이동으로 대체 → 흰 화면. 오리진 직통(EC2 내부 통신)은 해법이 아니다 — 그건 서버↔서버 얘기고, 이 요청은 방문자 브라우저가 보낸다. 브라우저를 Cloudflare 밖으로 돌리면 봇도 같은 길로 온다.
- **봇은 옛 키를 반드시 섞는다.** Security Events 샘플 20건 전부 `tagIds`를 포함. 실제 방문자는 옛 키를 만들 수 없다(링크는 새 키만 만들고, 옛 북마크는 미들웨어가 301).
- RSC 요청만 챌린지에서 빼는 안(`_rsc`·`RSC: 1`)은 버렸다 — 헤더 하나로 봇도 통과하고, RSC 요청도 SSR 비용이 같다.

## 함정

- **봇은 새 키도 섞는다**(`?category=sql-rdbms&tag=camfit&tagIds=10…`, `?error=unauthorized&groupId=6…`). 11-01 이후에도 사이트를 긁으며 옛 `updateArrayQuery`가 만든 혼합 주소를 모았다. → **새 키만 쓰는 주소도 봇 목록에 있을 수 있다.** 샘플엔 0/20이었지만, 그쪽으로 옮겨 오면 이 규칙은 못 막는다. 그때는 규칙 3 동작을 Managed Challenge로 되돌리거나(조건은 예전 것으로) 목록 엣지 캐시.
- **Cloudflare 이벤트의 Referer는 호스트만 기록된다**(`clientRefererHost`). 봇의 `www.bumang.xyz`는 서명이 아니다.
- Block 응답에는 `cf-mitigated` 헤더가 없다(챌린지는 `cf-mitigated: challenge`). curl로 구분할 때 참고.
- 무료 플랜 Security Analytics 필터에는 Path가 없다. Verified Bot Category는 있다.

연결: [[2026-11-20-blog-crawler-trap]] · [[2026-11-21-nginx-version-pin]]
