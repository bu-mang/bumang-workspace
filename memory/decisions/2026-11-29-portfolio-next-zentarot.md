---
name: 2026-11-29-portfolio-next-zentarot
description: sql-dojo가 끝나면 zentarot을 다시 시작한다 — zentarot은 서버를 둔다(sql-dojo는 서버 없음과 대비)
metadata:
  type: decision
  scope: portfolio
  date: 2026-11-29
  status: 확정(순서, 서버를 둔다) · "끝"의 기준과 배포 위치는 열림 · 2026-11-30 서버 스택은 Kotlin + Spring Boot로(2027년 하반기, [[2026-11-30-zentarot-server-spring]])
---

# sql-dojo 다음은 zentarot — zentarot은 서버를 둔다

**결정**
- **sql-dojo가 끝나면 zentarot을 진행한다.** 유저: "이 프로젝트 끝나면 zentarot도 진행해야겠다."
- **zentarot은 서버를 둔다.** 유저: "zentarot은 서버도 둘래". 같은 날 sql-dojo는 서버를 두지 않기로 했다(`sql-dojo/PLANNING.md` 2026-11-29).
- zentarot에는 이미 서버 코드가 있다. `apps/api`(NestJS · Drizzle · PostgreSQL, `cards`·`readings` 모듈)와 `packages/shared`(zod). 아직 배포한 적은 없다. 그래서 이 결정의 실제 뜻은 **"서버를 실제로 띄워 운영한다"**이다.

**이유**
- 동시에 둘을 만들지 않는다(aloha-sql을 나눌 때의 함정과 같다).
- zentarot은 워크스페이스 스택 시그니처(NestJS + Drizzle + PostgreSQL + Expo) 그대로다. 서버를 두는 쪽이 기본값이다.

**sql-dojo에서 zentarot으로 넘어갈 자산 (Claude 관찰)**
- 개발용 빌드와 네이티브 모듈 경험: 위젯, 광고, 스토어 결제, iCloud 키-값 저장소. zentarot에는 **"오늘의 카드" 위젯**이 자연스럽다(유저 확인 전, Claude의 안).
- 다국어(영어, 일본어, 한국어) 설정.
- 스토어 계정과 출시 절차(앱스토어 연 99달러, 구글 플레이 25달러 1회).

**함정**
- **Expo SDK 차이.** zentarot 모바일은 SDK 56, sql-dojo는 SDK 58이다. 다시 시작할 때 56 → 57 → 58로 한 단계씩 올린다.
- **계정이 생기면 스토어 규칙이 붙는다.** 앱 안에서 계정 삭제를 할 수 있어야 한다. 소셜 로그인을 넣으면 Apple 로그인 같은 개인정보 보호형 로그인도 같이 넣어야 한다. 개인정보처리방침이 필요하다.
- **배포 위치.** bumang-blog의 EC2는 t4g.micro(1GB)라 블로그 프론트·백엔드만으로도 빠듯하다(11월 CPU 경보). 같은 서버에 올릴지 따로 둘지는 열려 있다. 어디에 두든 [[2026-10-03-small-server-node-ops]] 규칙을 따른다.
- **"끝"의 기준이 없다.** sql-dojo의 무엇이 끝나면(첫 스토어 출시 등) 넘어가는지 정하지 않았다.

**상태**: 확정(순서, 서버를 둔다). "끝"의 기준과 배포 위치는 열림.
