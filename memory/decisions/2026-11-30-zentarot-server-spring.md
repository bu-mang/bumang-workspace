---
name: 2026-11-30-zentarot-server-spring
description: zentarot 서버는 Kotlin + Spring Boot로, 2027년 하반기 — 11-29의 "일단 Node"를 뒤집음, 스택 시그니처 이탈
metadata:
  type: decision
  scope: portfolio
  date: 2026-11-30
  status: 확정(Kotlin + Spring Boot, 2027년 하반기) · 지금 NestJS 코드 처리와 배포 위치는 열림
---

# zentarot 서버는 Kotlin + Spring Boot로 — 2027년 하반기

**결정**
- **zentarot의 서버(`apps/api`)는 NestJS 대신 Kotlin + Spring Boot로 만든다.** 유저가 2027년 목표를 정하면서 "하반기: zentarot(kotlin+spring)"이라고 했다.
- **시기**: sql-dojo가 2027년 상반기, zentarot이 2027년 하반기다. 포트폴리오 순서([[2026-11-29-portfolio-next-zentarot]])는 그대로다.
- 11-29의 "일단 젠타롯 서버는 노드로 하자"를 뒤집는다.

**이유**
- Spring 생태계(DI, JPA, Gradle)를 실제로 배포·운영하는 서버로 익힌다. 공부할 거리를 새 프로젝트로 열지 않고 이미 순서에 있는 프로젝트에 얹는다.

**함정 (Claude 메모)**
- **스택 시그니처 이탈.** 루트 `CLAUDE.md`의 백엔드 기본값은 NestJS다. 의도된 이탈로 적었다.
- **zod 공유 스키마(`packages/shared`)를 서버가 못 쓴다.** 매니저 노트가 "포트폴리오에서 가장 깔끔한 계약 구조"라고 한 패턴이다. 서버의 OpenAPI 명세로 모바일 타입을 만드는 식으로 바꾼다.
- **모노레포에 Gradle이 같이 산다.** pnpm + turbo 안에 둘지, 서버를 떼어 낼지 정해야 한다.
- **Kotlin + Spring + JPA는 `allopen`·`noarg` 플러그인이 필요하다.**
- **JVM 메모리.** 배포 후보인 bumang-blog의 t4g.micro(1GB)는 더 빠듯하다. [[2026-10-03-small-server-node-ops]]는 Node 기준이라 그대로 맞지 않는다.

**상태**: 확정. 정본은 `zentarot/PLANNING.md` 2026-11-30.
