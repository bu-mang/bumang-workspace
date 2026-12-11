---
name: 2026-12-12-chess-coach-mcp
description: 체스 공부(1450→1800)는 기성 MCP chess-coach-mcp로 시작 — Stockfish가 판정, LLM은 설명만. mcp<2로 고정해야 뜬다
metadata:
  type: decision
  scope: personal
  date: 2026-12-12
  status: 확정 · 설치·시험 끝(chess.com bu-mang 래피드 20판 진단) · 첫 드릴 세션 끝(2026-12-12, 기록과 아쉬운 점 목록은 비공개 sob-vault/chess/). 새 프로젝트로 만들지는 써 본 뒤 정함
---

# 체스 공부 하네스는 chess-coach-mcp로 시작

## 결정
- chess.com `bu-mang`(현재 래피드 1450 안팎, 목표 1800)의 공부 도구로 **chess-coach-mcp 0.1.1**(PyPI, MIT, github.com/parkseokjune/chess-coach-mcp)을 쓴다.
- 개인 설정(`~/.claude-personal`)의 user 범위 MCP `chess-coach`로 등록: `uvx --with 'mcp<2' chess-coach-mcp@0.1.1`, `STOCKFISH_PATH=/opt/homebrew/bin/stockfish`, 스레드 4. Stockfish 19·uv는 brew로 설치.
- 직접 만들기는 보류. 기성품이 못 하는 것(실수 패턴의 장기 누적, 그에 맞춘 출제)이 아쉬워지면 그때 sql-dojo의 출제→채점→오답 흐름을 옮겨 새 프로젝트로.

## 이유
- GPT와 둔 세션에서 LLM이 룰을 자주 틀렸다. 판 상태·합법수·평가는 python-chess와 Stockfish가 맡고 LLM은 "왜"만 설명하는 구조라야 믿을 수 있다.
- 이 패키지는 내 대국을 가져와 약점 진단(diagnose_weaknesses)과 내 실수 자리로 드릴(recommend_drills)까지 하고, 한국어 라벨이 있다.

## 함정
- 패키지가 `mcp>=1.28`만 걸어 둬서 그냥 `uvx`로 돌리면 mcp 2.x가 깔려 `mcp.server.fastmcp`가 없다며 죽는다 → **`--with 'mcp<2'` 필수**. 버전도 0.1.1로 고정.
- 전술 모티프 태그(백랭크 · 행잉 등)는 휴리스틱이라 잘못 붙는 게 많다(첫 진단의 "백랭크 20회"는 대부분 엉뚱한 자리). 엔진의 실수 판정과 최선수는 믿고, 태그는 참고만.
- 진단 결과 정확도(88.9)는 이 도구 계산이라 chess.com 정확도와 다르다.

## 첫 진단 (래피드 20판, depth 12)
- 수 603개 중 대실수 25 · 실수 28 — 판당 대실수 1.25개.
- 단계별 ACPL: 오프닝 34.5 · **미들게임 86.2** · 엔드게임 74.1 → 오프닝 공부는 우선순위 아님.
- 대실수의 40%가 30수 이후(피로·시간 압박 추정).
