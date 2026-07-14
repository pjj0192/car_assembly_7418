# Plan 5 — 전체 회귀 테스트 및 마무리 정리 (python/assemble.py)

## 목적

Plan_1~4를 거치며 `python/assemble.py`는 다음과 같이 바뀌었다.

- Plan_1: characterization test 22개 작성 (기준선 확보)
- Plan_2: 매직 넘버 → 상수 치환
- Plan_3: 전역 상태(`q0`~`q4`) 제거 → `CarSelections` 클래스로 캡슐화, 조합 검증 로직을 메서드로 이동
- Plan_4: I/O(print/input/clear/delay)를 `ConsoleIO`/`TestableIO`로 추상화

이번 Plan_5는 새로운 구조 변경 없이, **최종 회귀 검증과 남은 잔여 항목 정리**만 수행하고
리팩토링 사이클을 마무리하는 단계다.

## 처리할 잔여 항목

1. **`step = 0` → `step = CarType_Q` 수정 커밋** — Plan_2에서 놓쳤던 매직 넘버로,
   이미 수정을 적용해 22개 테스트 통과를 확인했으나 아직 커밋되지 않은 상태다. 이 단계에서 커밋한다.
2. **네이밍 일관성 검토** — `CarType_Q`, `Engine_Q`, `SteeringSystem_Q`, `Run_Test`는 파스칼 케이스인데
   `brakeSystem_Q`만 소문자로 시작한다. 이는 원본 `assemble.py`와 `v2/Assemble.java`(`BrakeSystem_Q`와
   달리 python 쪽은 원래부터 `brakeSystem_Q`였음, 참고: `java/assemble.java`도 `brakeSystem_Q`로 동일한
   불일치를 갖고 있었음) 양쪽에서부터 있던 사소한 불일치다.
   **결정: 이번 리팩토링 범위에서는 손대지 않는다.** 순수 변수명 대소문자 변경은 동작 변경 위험이 없는
   trivial rename이지만, Entire_plan.md의 목표(리팩토링 범위 확정)에 포함되지 않은 항목까지 넓히지 않기
   위해 그대로 둔다. 필요하면 별도 요청 시 처리한다.

## 회귀 검증 절차

1. `pytest python/` 실행 — Plan_1의 22개 characterization test가 모두 통과해야 한다.
2. 원본(리팩토링 시작 시점 커밋)과 현재 버전을 동일한 입력 시나리오로 각각 실행하여 표준출력을 바이트 단위로
   비교한다. 아래 12개 시나리오로 이미 1회 수행하여 전부 동일함을 확인했다 (본 대화 중 Explore 단계에서 검증 완료):
   - 정상 조합 PASS (Sedan+GM+MANDO+BOSCH)
   - 5가지 제한조건 위반 각각 1개씩 (Sedan+Continental, SUV+TOYOTA, Truck+WIA, Truck+Mando, Bosch브레이크+비Bosch조향)
   - 고장난 엔진으로 RUN
   - 차량 타입 범위 밖 입력 후 정상 진행
   - 숫자가 아닌 입력 후 정상 진행
   - 엔진 단계에서 뒤로가기 후 재진행
   - 완성 화면에서 처음으로 돌아가기 후 재진행
   - `exit` 단독 입력
   이 단계에서는 새로운 코드 변경이 없으므로 재검증은 생략하고, 위 결과를 그대로 최종 근거로 삼는다.
   단, **처리할 잔여 항목 1번(`step` 수정)을 커밋하기 전에 pytest만 다시 1회 실행**하여 회귀가 없는지 확인한다.
3. `python assemble.py`를 실제로 실행해 수동으로 한 번 더 정상 플로우를 확인한다 (Plan_4에서 이미 확인했으므로
   선택적 재확인).

## Entire_plan.md 최종 상태 반영

- 각 Plan(1~5)이 완료되었음을 Entire_plan.md에 표시한다.
- python 범위 리팩토링이 종료되었고, java/cpp는 이번 범위에서 다루지 않았음을 최종적으로 재확인 문구로 남긴다.

## 완료 조건 (Definition of Done)

- 잔여 항목(`step = CarType_Q`)이 커밋된다.
- `pytest python/`가 22개 테스트 모두 통과한 상태로 최종 커밋된다.
- Entire_plan.md에 모든 Plan이 완료 처리된다.
- 커밋된 작업을 `origin/refactoring`에 push할지 여부를 사용자에게 확인한다 (원격 반영은 사용자 승인 후 진행).

## 다음 단계

이 Plan_5를 끝으로 Entire_plan.md에 정의된 python 리팩토링 범위가 종료된다. 이후 추가 리팩토링(예: java/cpp 확장,
`refactoring` 브랜치의 `master` 병합 여부 등)은 새로운 Entire_plan 또는 별도 논의로 다룬다.
