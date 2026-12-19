---
name: 2026-12-20-local-workflow
description: 로컬 검증 및 인계 훅
metadata:
  type: decision
  scope: portfolio
  date: 2026-12-20
  status: 확정
---

## 결정
Claude와 Codex의 공용 훅으로 작업 시작과 변경 추적, 종료 전 검증 확인, 자동 인계 기록을 연결한다. 구현 마무리의 테스트 선택과 실행은 quality가 맡는다.

## 이유
매 편집마다 프로젝트 전체를 실행하지 않고 확인이 빠진 변경을 발견한다. 대화와 원격 연동을 제외하고 기록은 로컬에 보관한다.

## 상태
등록 및 모의 이벤트 검증 완료. Codex에서 새 훅을 실행하려면 사용자 신뢰가 필요하다.
