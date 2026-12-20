---
name: 2026-12-20-specialist-workflows
description: 공용 검증과 세 전문 분야의 재사용 절차 추가
metadata:
  type: decision
  scope: portfolio
  date: 2026-12-20
  status: 확정
---

## 결정
공용 deploy·debug·browser-qa와 모바일·AI·게임 기획의 검증 절차 각 두 개를 추가한다. 공용 원본과 Codex 상대 링크 구조를 유지한다.

## 이유
반복 작업에서 빠뜨리기 쉬운 검증 단계와 판정 근거가 있는 경우만 분리한다. 일반적인 역할 지식과 설계 조언은 기존 에이전트에서 유지한다.

## 상태
워크스페이스 스킬 31개 중 21개를 두 도구가 공유한다. 도구 호출과 운영 권한은 기존 범위를 유지한다.
