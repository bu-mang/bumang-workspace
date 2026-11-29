---
name: 2026-11-17-aloha-sql-godot
description: aloha-sql 엔진을 Unity에서 Godot으로 바꾸고, "결제가 있으면 Unity" 규칙을 없앤다. C++(GDExtension)을 자주 쓴다
metadata:
  type: decision
  scope: portfolio
  date: 2026-11-17
  status: 확정
---

# aloha-sql은 Godot으로 — 엔진 결제 규칙은 없앤다

**결정**

- aloha-sql을 **Godot**으로 만든다. [[2026-10-04-sql-game-unity]]의 엔진 결정과 [[2026-10-11-engine-choice-payment-rule]]의 "Unity 유지"를 뒤집는다.
- **"인앱결제·광고가 있으면 Unity, 완전히 없을 때만 Godot" 규칙을 없앤다.** 유저: "그 공식 없애. 그냥 godot으로 간다." aloha-sql의 1회 해금(약 3,400원)은 그대로다. 결제가 있어도 Godot이다.
- **C++을 자주 쓴다**(GDExtension · godot-cpp). 그래서 엔진은 기본판을 받는다. .NET판은 C#을 쓸 때만 필요하다.

**이유**

- 유저가 이번에 따로 말하지는 않았다. 기록으로 보면 유저의 기준(AI 생산성, "GUI에 예속되지 않고 코드로 명시적으로")으로는 원래 Godot이 나았고, Unity에 남은 이유는 결제 하나였다.

**함정**

- **iOS 결제가 약한 고리다(2026-11-17 조사).** 안드로이드는 Godot 공식 플러그인(GodotGooglePlayBilling)이 있다. iOS는 공식이 없고 서드파티 godot-iap(StoreKit 2와 Play Billing, 1.0 베타)에 기대야 한다. 결제를 붙일 때 그 시점의 상태를 다시 확인한다.
- **스택 시그니처 이탈은 그대로 의도된 것이다.** 엔진만 바뀌었다.
- 다음 게임의 엔진은 규칙 없이 그때 고른다. 유저의 취향은 Godot 쪽이다(코드로 명시적으로).

**상태**: 확정. 레포는 2026-11-26에 Godot 프로젝트로 옮겼다(마지막 Unity 상태는 태그 `unity-final`). 바뀌는 것의 목록과 남은 열린 것(GDScript와 C++의 나눔, SQLite 감싸기, 테스트 도구)은 `aloha-sql/PLANNING.md`의 2026-11-17 "엔진을 Godot으로 바꾼다" 항목.
