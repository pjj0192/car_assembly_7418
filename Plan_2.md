# Plan 2 — 매직 넘버 제거 (python/assemble.py)

## 목적

`assemble.py` 상단에는 이미 `CarType_Q`, `Engine_Q`, `brakeSystem_Q`, `SteeringSystem_Q`, `Run_Test`,
`SEDAN`, `SUV`, `TRUCK`, `GM`, `TOYOTA`, `WIA`, `MANDO`, `CONTINENTAL`, `BOSCH_B`, `BOSCH_S`, `MOBIS` 상수가
정의되어 있다. 하지만 실제로 이 상수들을 사용하지 않고 원시 숫자 리터럴(0,1,2,3,4)을 그대로 비교/분기에 쓰는
곳이 대부분이다 (`is_valid_check`/`test_produced_car`만 예외적으로 상수를 이미 사용 중).

이번 단계의 목적은 **동작을 전혀 바꾸지 않고**, 이미 선언된 상수를 실제로 사용하도록 코드를 정리하고,
아직 이름이 없는 개념(고장난 엔진=4, RUN 액션=1, TEST 액션=2)에는 새 상수를 추가하는 것이다.

## 범위 조정 (Entire_plan.md 대비)

Entire_plan.md의 Plan_2 설명에는 "전역 변수명 개선"도 포함되어 있었으나, 전역 변수(`q0`~`q4`)의 구조 자체는
Plan_3에서 캡슐화하며 다시 손대게 되므로 이번 단계에서는 다루지 않는다 (중복 작업 방지). 이번 Plan_2는
**매직 넘버 → 상수 치환**에만 집중한다.

## 세부 작업

### 1) 새로 추가할 상수

```python
BROKEN_ENGINE = 4   # 고장난 엔진 (엔진 선택 단계에서만 쓰이는 특수 값)
ACTION_RUN = 1       # Run/Test 단계에서 "RUN" 선택
ACTION_TEST = 2      # Run/Test 단계에서 "Test" 선택
```

### 2) 단계(step) 리터럴 → 단계 상수로 치환

다음 함수들에서 `step == 0/1/2/3/4`, `step = 1/2/3/4` 형태의 리터럴을
`CarType_Q`/`Engine_Q`/`brakeSystem_Q`/`SteeringSystem_Q`/`Run_Test`로 치환한다.

- `show_menu(step)`
- `is_valid_range(step, ans)`
- `main()`의 `while True` 루프 내 모든 `step ==`/`step =` 비교·대입

### 3) 유효 범위 상한값 → 도메인 상수로 치환

- `is_valid_range`의 차량 타입 범위: `ans < 1 or ans > 3` → `ans < SEDAN or ans > TRUCK`
- 엔진 범위: `ans < 0 or ans > 4` → `ans < 0 or ans > BROKEN_ENGINE`
- 제동장치 범위: `ans < 0 or ans > 3` → `ans < 0 or ans > BOSCH_B`
- 조향장치 범위: `ans < 0 or ans > 2` → `ans < 0 or ans > MOBIS`
- Run/Test 범위: `ans < 0 or ans > 2` → `ans < 0 or ans > ACTION_TEST`

### 4) 선택 함수의 분기 리터럴 → 부품 상수로 치환

- `select_car_type`: `a == 1/2/3` → `a == SEDAN/SUV/TRUCK`
- `select_engine`: `a == 1/2/3/4` → `a == GM/TOYOTA/WIA/BROKEN_ENGINE`
- `select_brake`: `a == 1/2/3` → `a == MANDO/CONTINENTAL/BOSCH_B`
- `select_steering`: `a == 1/2` → `a == BOSCH_S/MOBIS`

### 5) `run_produced_car()`의 출력 분기 리터럴 → 상수로 치환

- `q1 == 4` (고장난 엔진 체크) → `q1 == BROKEN_ENGINE`
- `q0 == 1/2/3` → `q0 == SEDAN/SUV/TRUCK`
- `q1 == 1/2/3` → `q1 == GM/TOYOTA/WIA`
- `q2 == 1/2/3` → `q2 == MANDO/CONTINENTAL/BOSCH_B`
- `q3 == 1/2` → `q3 == BOSCH_S/MOBIS`

### 6) `main()`의 Run/Test 액션 분기

- `if ans == 1: run_produced_car()` → `if ans == ACTION_RUN:`
- `elif ans == 2: ... test_produced_car()` → `elif ans == ACTION_TEST:`

### 건드리지 않는 것

- `ans == 0` (뒤로가기/처음으로) 는 특정 도메인 개념이 아니라 네비게이션 공통 센티널이므로 리터럴 `0`을 그대로 유지한다.
- `is_valid_check()`, `test_produced_car()`는 이미 상수를 사용 중이므로 변경하지 않는다.
- 전역 변수 `q0`~`q4`, 함수 시그니처, 출력 문자열은 변경하지 않는다.

## 검증 방법

- Action 단계 진행 중/후 `pytest python/` 를 실행하여 Plan_1에서 작성한 22개 characterization test가
  모두 그대로 통과하는지 확인한다. 하나라도 실패하면 리팩토링이 동작을 바꾼 것이므로 즉시 원인을 파악하고 수정한다.
- `git diff`로 로직 변경 없이 리터럴→상수 치환만 이루어졌는지 눈으로 확인한다 (조건식의 의미가 바뀌지 않았는지).

## 완료 조건 (Definition of Done)

- `assemble.py` 내 도메인 관련 매직 넘버가 전부 상수 참조로 치환된다 (네비게이션 센티널 `0`, `exit` 문자열 제외).
- Plan_1의 테스트 22개가 수정 없이 그대로 통과한다.
- 새 상수(`BROKEN_ENGINE`, `ACTION_RUN`, `ACTION_TEST`)가 기존 상수 선언부 스타일과 일관되게 추가된다.

## 다음 단계와의 연결

이 단계에서 상수가 정리되면, Plan_3(전역 상태 캡슐화)에서 `q0`~`q4`를 하나의 객체로 옮길 때
상수들을 키/속성 이름과 함께 자연스럽게 재사용할 수 있다.
