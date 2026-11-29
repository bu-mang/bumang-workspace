---
name: 2026-11-29-portfolio-next-aloha
description: zentarot 다음은 aloha — 순서는 sql-dojo → zentarot → aloha → 포토카드
metadata:
  type: decision
  scope: portfolio
  date: 2026-11-29
  status: 확정(aloha가 3번째) · 포토카드를 4번째로 민 건 Claude가 읽은 것
---

# zentarot 다음은 aloha

**결정**
- **zentarot이 끝나면 aloha를 다시 시작한다.** aloha는 눌라 섬의 관계 기반 게임이고 `aloha-sql` 레포를 쓴다. 유저: "아하. zentarot 다음에 aloha로 하자" — Claude가 "aloha가 순서에 없다"고 짚은 데 대한 답이다.
- 그래서 순서는 **sql-dojo(지금) → zentarot([[2026-11-29-portfolio-next-zentarot]]) → aloha → 포토카드([[2026-11-29-portfolio-next-photocard]])**다.
- **포토카드를 4번째로 민 건 Claude가 읽은 것이다.** 유저는 aloha를 zentarot 다음에 넣으라고만 했고, 포토카드를 빼라고 하지는 않았다.

**따라오는 것 (Claude 관찰)**
- **aloha는 두 프로젝트 동안 쉰다.** 마지막 커밋은 2026-11-29다(이 결정을 적을 때는 11-27이었고, 같은 날 정리 커밋이 붙었다).
- **세계의 정본과 세계를 키우는 곳이 갈린다.** 회사 Dojo, 눌라 섬, 인물의 정본은 aloha에 두기로 했다([[2026-11-29-aloha-sql-split]]). 그런데 실제로 이 세계를 먼저 쓰고 키우는 건 sql-dojo다. 쉬는 동안 sql-dojo에서 인물이나 회사 설정이 바뀌면 aloha 문서에도 적어야 둘이 어긋나지 않는다.
- **기술은 거의 이어지지 않는다.** aloha는 Godot 데스크톱이고, sql-dojo와 zentarot은 Expo 모바일이다. 이어지는 건 세계와 인물, 그리고 출시해 본 경험이다.

**미리 볼 함정 (확인 전)**
- **쉬는 동안 Godot 버전이 오른다.** 지금은 Godot 4.7에 godot-sqlite 4.9 플러그인이다. 다시 열 때 플러그인이 맞는지부터 본다.
- **SQL 없는 핵심 루프를 아직 정하지 않았다.** 레포에는 학습 게임 쪽 코드(노라 요청 1번 임시 화면)와 aloha 문서가 섞여 있다. 다시 시작할 때 첫 일은 관계 게임의 핵심 루프를 정하는 것이다.
- **판매 방식이 흔들린 채다.** 데스크톱으로 바꾸면서 앱스토어 전제였던 "3,400원 해금"이 흔들렸다([[2026-11-27-aloha-sql-desktop]]).
- **키보드 테스트 파일 정리가 남아 있다.** 장면, 프리셋, `project.godot` 4줄, `GODOT-NOTES.md` §6이다. 길게 쉬기 전에 치워 두는 편이 낫다. → 같은 날 지웠다.
- **"끝"의 기준이 여전히 없다.** 앞의 두 프로젝트가 끝나지 않으면 aloha 차례도 오지 않는다.

**상태**: 확정(aloha가 3번째). 포토카드 4번째는 Claude가 읽은 것이라 다르면 고친다.
