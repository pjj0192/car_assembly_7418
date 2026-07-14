# car_assembly

차량 조립(assemblyCar) 프로젝트를 리팩토링하기 위한 저장소입니다.
원본 소스는 https://github.com/mincoding-ai/assemblyCar 에서 그대로 가져왔으며(`cpp/`, `java/`, `python/`, `v2/`), 기능 변경이 아닌 **리팩토링**이 목적입니다.

## 작업 절차

모든 작업은 다음 순서를 따릅니다.

1. **Explore** — 관련 코드를 읽고 현재 구조/동작을 파악한다.
2. **Plan** — 리팩토링 계획을 문서로 작성한다.
3. **Action** — 계획에 따라 리팩토링 전 테스트 코드를 먼저 작성하고, 이를 기준으로 리팩토링을 진행한다.
4. **Commit** — 검증이 끝난 단위로 커밋한다.

## 계획 문서

- `Entire_plan.md`: 전체 리팩토링 계획.
- `Plan_1.md`, `Plan_2.md`, ...: `Entire_plan.md`를 세부 단계로 쪼갠 개별 계획. 각 단계는 독립적으로 Explore → Plan → Action → Commit 사이클을 거친다.

## 테스트 원칙

- 리팩토링 대상 코드를 변경하기 전에 반드시 Test Code를 먼저 작성한다.
- 테스트는 pycode(Python)로 작성하여 검증하며, 리팩토링 전후 동작이 동일한지 확인한 뒤에만 커밋한다.
