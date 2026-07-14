# Plan 1 — Characterization Test 작성 (python/assemble.py)

## 목적

`python/assemble.py`를 리팩토링하기 전에, **현재 동작을 그대로 고정**하는 pytest 테스트를 작성한다.
이 단계에서는 프로덕션 코드(`assemble.py`)를 전혀 수정하지 않는다. 테스트만 추가한다.

## 범위

`python/assemble.py`의 `main()` 루프를 통해 나타나는 대화형 흐름 전체를 검증한다. 단, `time.sleep`으로 인한
실제 지연은 테스트를 느리게 만들므로, 테스트에서는 `delay()`를 patch하여 무력화한다.

### 테스트 방식

- `main()`은 `input()`과 `print()`에 의존하는 구조이므로, `monkeypatch`로 `builtins.input`을 리스트 기반 stub으로 대체하고,
  `capsys`(pytest 내장)로 표준출력을 캡처해서 검증한다.
- `assemble.delay`는 `monkeypatch`로 no-op 처리한다.
- 입력 시퀀스가 소진되면 `input()` stub은 `StopIteration` 또는 `"exit"`를 반환하도록 하여 무한루프를 방지한다.
- 모듈 레벨 전역 변수(`q0`~`q4`)가 테스트 간 오염되지 않도록, 각 테스트 시작 전에 `assemble` 모듈을 리로드하거나
  전역 변수를 직접 초기화하는 fixture를 둔다. (현재 구조가 전역 상태를 쓰기 때문에 발생하는 테스트 격리 문제이며,
  이 문제 자체가 이후 Plan_3에서 전역 상태를 제거해야 하는 근거가 된다.)

## 테스트 케이스 목록

### A. 입력 유효성 검증 (`is_valid_range`)

1. 차량 타입 단계에서 범위 밖 값(0, 4) → 에러 메시지 출력 후 같은 단계 유지.
2. 엔진 단계에서 범위 밖 값(-1, 5) → 에러 메시지 출력.
3. 제동장치 단계에서 범위 밖 값(-1, 4) → 에러 메시지 출력.
4. 조향장치 단계에서 범위 밖 값(-1, 3) → 에러 메시지 출력.
5. Run/Test 단계에서 범위 밖 값(-1, 3) → 에러 메시지 출력.
6. 숫자가 아닌 입력("abc") → "ERROR :: 숫자만 입력 가능" 출력, 같은 단계 유지.

### B. 화면 흐름 (네비게이션)

7. 각 단계에서 `0` 입력 시 이전 단계로 돌아간다 (단, 차량 타입 단계에서는 `0`이 범위 밖이라 거부됨).
8. Run/Test 단계에서 `0` 입력 시 처음(차량 타입 선택) 화면으로 돌아간다.
9. `exit` 입력 시 "바이바이" 출력 후 루프 종료.

### C. 제한조건 (조합 규칙) — Entire_plan.md의 5가지 규칙

10. Sedan(1) + Continental(2) 제동장치 → Test 시 FAIL, "Sedan에는 Continental제동장치 사용 불가".
11. SUV(2) + TOYOTA(2) 엔진 → Test 시 FAIL, "SUV에는 TOYOTA엔진 사용 불가".
12. Truck(3) + WIA(3) 엔진 → Test 시 FAIL, "Truck에는 WIA엔진 사용 불가".
13. Truck(3) + MANDO(1) 제동장치 → Test 시 FAIL, "Truck에는 Mando제동장치 사용 불가".
14. BOSCH(3) 제동장치 + MOBIS(2) 조향장치(비 Bosch) → Test 시 FAIL, "Bosch제동장치에는 Bosch조향장치 이외 사용 불가".
15. 위 5가지 규칙에 모두 저촉되지 않는 정상 조합(Sedan+GM+MANDO+BOSCH) → Test 시 PASS.

### D. RUN 동작 (`run_produced_car`)

16. 제한조건에 저촉되는 조합으로 RUN → "자동차가 동작되지 않습니다" 출력, 부품 정보는 출력되지 않음.
17. 엔진이 고장난 경우(엔진 선택값 4)로 RUN → "엔진이 고장나있습니다."/"자동차가 움직이지 않습니다." 출력.
18. 정상 조합으로 RUN → Car Type / Engine / Brake / Steering 정보와 "자동차가 동작됩니다." 출력.

### E. 전체 시나리오 (end-to-end)

19. 처음부터 끝까지 정상 흐름으로 진행하여 RUN까지 도달하는 하나의 통합 시나리오 테스트.
20. 중간에 뒤로가기(`0`)를 섞어 사용해도 최종적으로 올바른 조합으로 도달하는 시나리오 테스트.

## 산출물

- `python/test_assemble.py` (신규) — 위 20개 케이스를 포함하는 pytest 테스트 모듈.
- 필요 시 `python/conftest.py` (신규) — 입력 stub/전역 상태 초기화용 공통 fixture.

## 완료 조건 (Definition of Done)

- `pytest python/` 실행 시 위 테스트가 모두 통과한다.
- 프로덕션 코드(`assemble.py`)는 한 줄도 수정하지 않는다.
- 테스트는 서로 독립적으로 실행 가능하다 (임의 순서로 실행해도 통과).

## 다음 단계와의 연결

이 테스트 스위트가 통과하는 상태를 기준선(baseline)으로 삼아, Plan_2 이후의 리팩토링마다
동일한 테스트를 재실행해 동작이 보존되었는지 확인한다.
