# Plan 4 — 입출력(I/O) 추상화 (python/assemble.py)

## 목적

지금까지 `assemble.py`의 모든 함수는 `print()`/`input()`/`time.sleep()`/`sys.stdout`을 직접 호출한다.
이 단계에서는 I/O를 추상화하여, 실제 콘솔에서 동작하는 구현과 테스트에서 입력을 주입하고 출력을 수집하는
구현을 분리한다. `v2/Assemble.java`(도메인 + 템플릿 메서드) / `AssembleConsole`(실제 콘솔 I/O) /
`AssembleTestable`(테스트용 I/O)의 3분할 구조에 대응하는 python 버전을 만드는 것이 목표다.

Plan_3에서 도메인 상태(`CarSelections`)를 이미 분리해 두었으므로, 이번 단계에서는 순수하게
"어떻게 출력하고 입력받는가"만 교체 가능하게 만들면 된다.

## 설계

### 1) I/O 클래스 두 개 도입

```python
class ConsoleIO:
    def println(self, msg=""):
        print(msg)

    def read_line(self):
        try:
            return input("INPUT > ")
        except EOFError:
            return None

    def clear(self):
        sys.stdout.write(CLEAR_SCREEN)
        sys.stdout.flush()

    def delay(self, ms):
        time.sleep(ms / 1000.0)


class TestableIO:
    def __init__(self, inputs):
        self._inputs = iter(inputs)
        self._output = []

    def println(self, msg=""):
        self._output.append(msg + "\n")

    def read_line(self):
        return next(self._inputs, None)

    def clear(self):
        pass  # 테스트에서는 화면 지우기 안 함 (v2의 AssembleTestable과 동일)

    def delay(self, ms):
        pass  # 테스트에서는 delay 안 함

    def get_output(self):
        return "".join(self._output)
```

- 두 클래스 모두 동일한 인터페이스(`println`, `read_line`, `clear`, `delay`)를 제공하는 덕 타이핑 방식이며,
  `v2`처럼 공식 추상 클래스를 강제하지는 않는다 (python다운 방식, ABC까지는 과하다고 판단).
- `read_line`이 `INPUT > ` 프롬프트 출력까지 담당하도록 하여, 기존 `main()`의
  `buf = input("INPUT > ").strip()` 동작(프롬프트 문구 포함)을 그대로 재현한다.

### 2) 기존 함수들에 `io` 매개변수 추가

아래 함수들은 전부 첫 번째 인자로 `io`를 받도록 시그니처를 바꾸고, 내부의 `print(...)` → `io.println(...)`,
`clear()` → `io.clear()`, `delay(ms)` → `io.delay(ms)`로 치환한다. 조건/문자열/순서는 전혀 바꾸지 않는다.

- `show_menu(io, step)`
- `is_valid_range(io, step, ans)` (에러 메시지 출력 부분)
- `select_car_type(io, selections, a)`, `select_engine`, `select_brake`, `select_steering` 동일
- `run_produced_car(io, selections)`
- `test_produced_car(io, selections)`
- `main(io)` — 루프 내부의 `input("INPUT > ")` 호출은 `io.read_line()`으로, `print("바이바이")`는
  `io.println("바이바이")`로, `print("ERROR :: ...")`도 전부 `io.println(...)`으로 치환.

모듈 레벨의 `delay()`, `clear()` 전역 함수는 `ConsoleIO`로 흡수되므로 제거한다.

### 3) 엔트리 포인트

```python
if __name__ == "__main__":
    main(ConsoleIO())
```

## 테스트 전환

이 단계가 끝나면 `python/test_assemble.py`는 더 이상 `monkeypatch`로 `builtins.input`/`capsys`를 다루거나
`importlib.reload`로 모듈 상태를 초기화할 필요가 없어진다 (Plan_1 당시 이 두 가지가 필요했던 이유 자체가
"전역 상태 + 직접 I/O 호출" 때문이었고, Plan_3·Plan_4를 거치며 모두 해소된다).

- `python/conftest.py`의 `run_main` fixture를 `TestableIO(inputs)`를 만들어 `main(io)`를 호출하고
  `io.get_output()`을 반환하는 방식으로 다시 작성한다.
- **중요**: `test_assemble.py`에 있는 20여 개 테스트 케이스의 입력 시퀀스와 `assert ... in out` 문구는
  절대 바꾸지 않는다. 오직 "출력을 얻는 방법"만 바뀌는 것이며, 검증하는 동작 자체는 Plan_1 기준선과 동일해야 한다.
- 이 변경으로 인해 테스트가 하나라도 실패하면, 그것은 I/O 추상화 과정에서 실수로 동작이 바뀌었다는 신호이므로
  프로덕션 코드를 다시 점검한다 (테스트 기대값을 낮추는 방식으로 맞추지 않는다).

## 건드리지 않는 것

- `CarSelections`와 `is_valid_check()`의 도메인 로직 (Plan_3 결과물) — 이 단계는 순수 I/O 계층만 다룬다.
- 상수(`SEDAN` 등, Plan_2 결과물), 출력 문자열, 메뉴 순서, 조합 규칙.

## 완료 조건 (Definition of Done)

- `print`/`input`/`time.sleep`/`sys.stdout` 직접 호출이 `ConsoleIO`/`TestableIO` 내부로만 국한된다.
- 나머지 모든 함수는 `io` 객체를 통해서만 화면에 출력하거나 입력을 받는다.
- `test_assemble.py`가 `TestableIO` 기반으로 재작성되고, 기존 assertion 내용은 그대로 유지된 채 전부 통과한다.
- `python assemble.py`를 직접 실행했을 때 기존과 동일하게 콘솔에서 동작한다 (수동 확인 1회 권장).

## 다음 단계와의 연결

이제 도메인(`CarSelections`)과 I/O(`ConsoleIO`/`TestableIO`)가 완전히 분리되어 `v2`가 보여준 목표
아키텍처에 도달한다. Plan_5에서는 전체 회귀 테스트, 남은 정리(문서/주석/네이밍 재확인)를 진행하며
python 범위의 리팩토링을 마무리한다.
