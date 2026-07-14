# Plan 3 — 전역 상태 캡슐화 + 조합 검증 로직 분리 (python/assemble.py)

(원래 Entire_plan.md의 Plan_3과 Plan_4를 병합한 단계. 두 작업이 같은 데이터(`q0`~`q3`)를 다루고
범위가 크지 않아 하나의 Explore → Plan → Action → Commit 사이클로 진행한다.)

## 목적

1. 전역 가변 변수 `q0`~`q4`를 제거하고, 하나의 상태 객체로 캡슐화한다.
2. 조합 검증 규칙(`is_valid_check`)을 그 상태 객체의 메서드로 옮겨, "부품 선택 상태"와 "그 상태가 유효한지 판단하는 규칙"을
   같은 곳에 두는 응집도 높은 구조로 만든다 (`v2/Assemble.java`의 `stack` 배열 + `isValidCheck()`에 대응).
3. 여전히 이 단계에서는 print/input 등 I/O는 그대로 함수 안에 남겨둔다 (I/O 분리는 Plan_4에서 다룸).

## 현재 문제

- `q0, q1, q2, q3, q4 = 0` 전역 변수 중 `q4`는 어디에서도 읽히지 않는 죽은 변수다 (step은 `main()`의 지역 변수로 별도 관리됨).
- `select_car_type` 등 4개 함수가 각각 `global qN` 선언 후 대입한다 — 상태 변경 지점이 함수마다 흩어져 있다.
- `is_valid_check()`, `run_produced_car()`, `test_produced_car()`가 전역 `q0`~`q3`를 직접 참조한다 — 테스트 격리 시
  모듈을 매번 `importlib.reload`해야 했던 이유이기도 하다 (Plan_1의 `conftest.py` fixture 참고).

## 설계

### 1) 상태 객체 도입

```python
class CarSelections:
    def __init__(self):
        self.car_type = 0
        self.engine = 0
        self.brake = 0
        self.steering = 0

    def is_valid_check(self):
        if self.car_type == SEDAN and self.brake == CONTINENTAL:
            return False
        if self.car_type == SUV and self.engine == TOYOTA:
            return False
        if self.car_type == TRUCK and self.engine == WIA:
            return False
        if self.car_type == TRUCK and self.brake == MANDO:
            return False
        if self.brake == BOSCH_B and self.steering != BOSCH_S:
            return False
        return True
```

- 필드명은 `q0~q3`보다 의미가 드러나도록 `car_type/engine/brake/steering`으로 짓는다 (Entire_plan.md에서
  Plan_2 때 미루기로 한 "전역 변수명 개선"이 여기서 자연스럽게 이루어진다).
- 죽은 변수였던 `q4`는 그대로 제거한다 (동작에 영향 없음 — 애초에 미사용).
- `is_valid_check`의 조건식 내용/순서는 절대 바꾸지 않고 필드 이름만 치환한다.

### 2) 상태를 전역이 아니라 `main()`에서 생성해 전달

- `main()` 시작 시 `selections = CarSelections()` 로 한 번 생성.
- `select_car_type`, `select_engine`, `select_brake`, `select_steering`, `run_produced_car`,
  `test_produced_car`, `is_valid_check` 관련 호출부는 모두 `selections`를 인자로 받도록 시그니처를 바꾼다.
  - `select_car_type(selections, ans)` 형태로 첫 인자에 상태 객체를 받고, 내부에서 `selections.car_type = a` 로 대입.
  - `global qN` 선언은 전부 제거된다.
  - `run_produced_car(selections)`, `test_produced_car(selections)`도 동일하게 상태 객체를 받아 `selections.car_type` 등으로 참조.
- 모듈 레벨의 `q0`~`q4` 선언 자체를 삭제한다.

### 3) 유지할 것

- `is_valid_range(step, ans)`는 도메인 상태와 무관(입력 범위만 검사)하므로 그대로 순수 함수로 남긴다.
- 출력 메시지, 함수 호출 순서, `delay()` 타이밍은 변경하지 않는다.
- 상수(`SEDAN`, `CONTINENTAL` 등, Plan_2에서 정리한 것들)는 그대로 사용한다.

## 테스트 영향 (Plan_1 테스트 스위트 업데이트)

- 전역 상태가 사라지므로 `python/conftest.py`의 `app` fixture에서 `importlib.reload(assemble)`로 전역을 초기화하던
  방식이 더 이상 필요 없어진다 — 다만 `main()` 시그니처와 동작(입출력)은 그대로이므로, `test_assemble.py`의 20여 개
  테스트 자체는 **수정 없이 그대로 통과해야 한다**. `conftest.py`의 reload 로직은 유지해도 무해하지만, 이번 단계에서는
  최소 변경 원칙에 따라 그대로 두고 회귀만 확인한다 (fixture 단순화는 필요 시 별도로 판단).
- `pytest python/` 실행 결과가 이번 단계 전후로 동일(22 passed)해야 한다.

## 완료 조건 (Definition of Done)

- 전역 변수 `q0`~`q4` 선언이 모듈에서 완전히 사라진다.
- `CarSelections` 클래스가 상태 4개 필드와 `is_valid_check` 메서드를 갖는다.
- `select_*`, `run_produced_car`, `test_produced_car`가 상태 객체를 명시적으로 인자로 받는다.
- Plan_1의 22개 테스트가 수정 없이 그대로 통과한다.
- `git diff`로 출력 문자열/조건 로직이 실수로 바뀌지 않았는지 확인한다.

## 다음 단계와의 연결

상태가 하나의 객체로 모이면, Plan_4에서 print/input/clear/delay를 추상화할 때
"상태(`CarSelections`) + 동작(step machine)"과 "I/O"를 깔끔하게 분리해 `v2`의
`Assemble`(도메인) / `AssembleConsole`·`AssembleTestable`(I/O) 구조에 대응시키기 쉬워진다.
