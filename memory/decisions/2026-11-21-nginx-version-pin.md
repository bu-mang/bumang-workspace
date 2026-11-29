---
name: 2026-11-21-nginx-version-pin
description: bumang-blog nginx를 떠다니는 태그(nginx:alpine)에서 nginx:1.31.9-alpine 고정으로, 배포 때 docker restart 대신 컨테이너 재생성(up --force-recreate). restart는 새 이미지를 안 받아 서버가 몇 달째 옛 버전에 멈춰 있었다
metadata:
  type: decision
  scope: bumang-blog
  date: 2026-11-21
  status: 확정 (백엔드 d1577b2 배포, 서버에서 nginx:1.31.9-alpine 기동 확인)
---

# nginx 버전 고정 + 배포 때 컨테이너 재생성

## 계기

2026-11-18 nginx가 1.31.9 / 1.30.7을 내며 취약점 10건을 고쳤다. 우리 설정(`listen 443 ssl http2`, TLS 1.3)에 걸리는 것:

| CVE | 내용 | 등급 |
|---|---|---|
| CVE-2026-123007 | HTTP/2 흐름 제어 메모리 손상 (RCE 보고도 있음) | Major |
| CVE-2026-123633 | HTTP/2 use-after-free | Medium |
| CVE-2026-118899 | TLS 1.3 요청 본문 읽다 무한 루프 | Major |

mail·stream·resolver·HTTP/3·PROXY protocol·alias+try_files 건은 해당 없음(안 씀).

## 왜 옛 버전에 멈춰 있었나

compose는 `image: nginx:alpine`(떠다니는 태그)인데 배포 워크플로가 `docker restart bumang_blog_nginx`만 했다. **restart는 기존 컨테이너를 다시 켤 뿐 새 이미지를 받지 않는다.** 그래서 컨테이너를 처음 만든 날 버전(7월 기록 1.31.2)에 계속 머물렀다. compose 태그를 바꿔도 restart로는 반영되지 않는다.

## 결정

1. `docker-compose.prod.yaml`: `nginx:1.31.9-alpine`으로 **고정**. 올릴 땐 이 줄을 바꾸고, 그 버전으로 `nginx -t`를 먼저 돌린다.
2. 워크플로: `docker restart` → `docker-compose ... up -d --no-deps --force-recreate nginx`.
   - restart와 비용이 같다(끊김 2~3초, 고정 태그라 이미지는 첫 배포 때만 받음). DNS 갱신·conf 반영은 둘 다 되고, **compose 변경(이미지·포트·볼륨)은 재생성만 반영**한다.
   - nginx 컨테이너는 상태가 없어(로그 stdout, 인증서는 마운트) 매번 새로 만들어도 잃을 게 없다.
   - `--no-deps`: app·frontend는 건드리지 않는다.

## 함정

- **급하지 않았던 이유**: EC2 보안 그룹이 80·443을 Cloudflare 대역만 허용 → 공격자가 nginx에 HTTP/2 프레임을 직접 못 보낸다. 다만 Cloudflare→오리진이 HTTP/2인지("HTTP/2 to Origin")는 확인 안 함.
- **밖에서 nginx 버전을 확인할 수 없다**: Cloudflare가 `Server` 헤더를 바꾸고, curl UA는 `Block bad bots` 규칙에 403. 버전은 Actions 로그의 `docker ps`(이미지 이름)나 SSH로 본다.
- **curl 헬스체크는 브라우저 UA로** 해야 한다. 기본 curl UA는 Cloudflare에서 0.4초 403이라 장애처럼 보인다.
- push 직전 원격에 유저의 PR 머지 커밋이 있어 push가 실패했다(push-personal.sh는 에러를 숨기고 ✗만 찍음). `git fetch` → `rebase --autostash` 후 재push.

## 열린 항목

- 설정 오류 대비: 재생성 직전에 `docker-compose ... run --rm --no-deps nginx nginx -t`를 넣으면 conf 오류 때 배포가 멈추고 기존 nginx가 산다. 제안만 함.

연결: [[2026-11-20-blog-crawler-trap]] · [[2026-10-03-small-server-node-ops]]
