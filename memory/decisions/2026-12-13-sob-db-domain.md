---
name: 2026-12-13-sob-db-domain
description: SoB 운영 DB는 블로그 PostgreSQL을 같이 쓰고(데이터베이스·역할만 따로), API 주소는 sob.bumang.xyz
metadata:
  type: decision
  scope: cross-project
  date: 2026-12-13
  status: 확정 · 블로그 PostgreSQL 15 → 19는 2026-12-13에 끝남 · 주소는 블로그 nginx로 받는다(Tunnel 아님)
---

# SoB — DB는 블로그와 공유, 도메인은 sob.bumang.xyz

**결정 (유저, 2026-12-13)**
- 운영 DB는 블로그의 PostgreSQL을 같이 쓴다("블로그 Postgresql db와 공유하는게 좋을거 같다"). 데이터베이스와 역할은 나눈다.
- API 주소는 `sob.bumang.xyz`("좋아").

**이유 (Claude 정리)**
- t4g.micro의 메모리를 블로그와 나눠 쓴다. PostgreSQL을 하나 더 띄우지 않는다.

**함정 (Claude 메모)**
- 블로그 운영은 PostgreSQL 15, SoB는 19다. 블로그를 19로 올려 맞춘다(유저 제안, 로컬에서 TypeORM 호환 확인). 이미지 태그만 바꾸면 DB가 안 뜬다 — 덤프 · 복원으로 옮긴다.
- 블로그 DB 컨테이너 한도는 100MB다. 앞으로 블로그 DB의 버전 · 메모리 · 재시작을 건드리면 SoB도 같이 영향을 받는다.

**상태**: 확정. 배포 전에 맞출 것의 정본은 `sources-of-bumang/PLANNING.md` 2026-12-13. [[2026-12-03-sob-build-now]]
