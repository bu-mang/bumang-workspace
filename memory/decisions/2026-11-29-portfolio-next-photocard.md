---
name: 2026-11-29-portfolio-next-photocard
description: zentarot 다음은 포토카드 만들기 앱 — 순서는 sql-dojo → zentarot → 포토카드
metadata:
  type: decision
  scope: portfolio
  date: 2026-11-29
  status: 확정(zentarot 뒤) · 같은 날 aloha가 zentarot 다음에 들어와 4번째로 밀림 · 앱의 모양은 전부 열림
---

# zentarot 다음은 포토카드 만들기 앱

**결정**
- **zentarot이 끝나면 '포토카드' 만들기 앱을 만든다.** 유저: "zentarot 끝나고 나서는 '포토카드' 만들기 앱을 만들어야겠다"
- 그래서 순서는 **sql-dojo(지금) → zentarot([[2026-11-29-portfolio-next-zentarot]]) → 포토카드**다.
- 아직 폴더도 레포도 없다. 시작할 때 루트 `CLAUDE.md`의 "새 프로젝트를 추가하는 법"을 따른다.

**zentarot에서 넘어갈 자산 (Claude 관찰)**
- 둘 다 **카드**다. zentarot의 베이크 2.5D 카드 렌더링(Skia), 카드 뒤집기와 기울이기 연출이 포토카드의 홀로그램·반짝이 효과로 바로 이어진다. 순서가 맞다.
- sql-dojo에서 쌓을 위젯, 스토어 결제, 다국어, 출시 절차도 그대로 쓴다.

**미리 볼 함정 (확인 전)**
- **서버를 둘지**가 앱의 모양을 가른다. 혼자 만들고 저장만 하면 서버가 없어도 된다. 다른 사람과 나누거나 교환하면 서버가 필요하다.
- **나누는 기능을 넣으면** 앱스토어의 사용자 생성 콘텐츠 규칙(신고, 차단, 걸러내기)이 붙는다. 사진 속 인물의 초상권과 저작권 문제도 생긴다. 기기 안에서만 만들고 저장하면 이 짐이 거의 없다.
- 카메라와 사진 보관함 권한이 필요하다. 인쇄용으로 내보내려면 실제 크기(포토카드는 흔히 55×85mm 안팎)와 해상도를 정해야 한다.
- **aloha가 순서에 없다.** aloha-sql 레포는 aloha의 것으로 남았는데, 언제 하는지는 정하지 않았다. → 같은 날 정함: zentarot 다음([[2026-11-29-portfolio-next-aloha]]).

**상태**: 확정(zentarot 뒤). **같은 날 aloha가 zentarot 다음에 들어와 4번째로 밀렸다**([[2026-11-29-portfolio-next-aloha]] — 4번째는 Claude가 읽은 것). 앱의 모양(서버, 나누기, 인쇄)은 전부 열림.
