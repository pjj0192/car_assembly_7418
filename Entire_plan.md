# Entire Plan — car_assembly Refactoring

## 배경

이 저장소에는 동일한 "차량 조립 콘솔 시뮬레이션"이 4가지 형태로 존재한다.

- `python/assemble.py` — 절차적 구현. 전역 변수(`q0`~`q4`)로 상태를 관리.
- `java/assemble.java` — 절차적 구현(전역 대신 `stack` 배열 사용), 로직/입출력 분리 없음.
- `cpp/assemble.cpp` — 위와 동일한 구조의 C 스타일 구현.
- `v2/*.java` — 이미 리팩토링된 참고 버전. `Assemble`(추상 클래스, 도메인 로직 + 템플릿 메서드) / `AssembleConsole`(실제 콘솔 I/O) / `AssembleTestable`(테스트용 I/O, 입력을 배열로 주입하고 출력을 문자열로 수집) / `UnitTest`(JUnit)로 역할이 분리되어 있다.

즉 `v2`는 "이 프로젝트가 리팩토링을 통해 도달하려는 목표 아키텍처"의 예시로 볼 수 있다:
도메인 로직(상태 전이, 유효성 검사, 조합 규칙)과 I/O(콘솔 출력, 입력, 화면 클리어, 딜레이)를 분리하고, I/O를 추상화해 테스트 가능하게 만드는 것.

## 차량 제조 순서 (도메인 프로세스)

1. **자동차 타입 선택**: 세단(Sedan) / SUV / 트럭(Truck)
2. **부품 선택**: 엔진(GM/TOYOTA/WIA) → 제동장치(MANDO/CONTINENTAL/BOSCH) → 조향장치(BOSCH/MOBIS)
3. **완성 차량 테스트**: 선택한 부품 조합이 해당 자동차 타입에 사용 가능한지 검사(제한조건 참고)

## 제한조건 (조합 규칙)

**제한조건 1 — 부품 간 호환성**

- 제동장치로 Bosch 제품을 사용했다면, 조향장치도 반드시 Bosch 제품을 사용해야 한다. (타사 제품과 호환되지 않는다.)

**제한조건 2 — 차량 타입별 사용 불가 부품**

- Continental은 Sedan용 제동장치를 만들지 않는다 → 세단에 Continental 제품 사용 불가.
- 도요타(TOYOTA)는 SUV용 엔진을 만들지 않는다 → SUV에 TOYOTA 엔진 사용 불가.
- WIA는 Truck용 엔진을 만들지 않는다 → 트럭에 WIA 엔진 사용 불가.
- Mando는 Truck용 제동장치를 만들지 않는다 → 트럭에 Mando 제동장치 사용 불가.

이 제한조건들은 현재 `python/assemble.py`의 `is_valid_check`/`test_produced_car`, `java/assemble.java`·`v2/Assemble.java`의 `isValidCheck`/`testProducedCar`, `cpp/assemble.cpp`의 `isValidCheck`/`testProducedCar`에 이미 하드코딩된 5가지 조건과 정확히 일치한다. 리팩토링 시 이 규칙들은 **동작 변경 없이** 더 명확한 도메인 표현(예: 호환성 테이블, 규칙 객체 목록 등)으로 옮기는 것을 목표로 하며, characterization test는 이 5가지 규칙을 모두 케이스로 포함해야 한다.

## 목표

1. 기능적 동작(behavior)은 절대 변경하지 않는다 — 출력 문구, 메뉴 흐름, 유효성 검사 범위, 조합 규칙(불가 조합 5가지) 전부 동일하게 유지.
2. 리팩토링 우선 대상은 `python/assemble.py`로 하고, pycode(pytest)로 검증하며 진행한다.
3. 전역 가변 상태 제거, 절차형 코드를 역할별로 분리(도메인 로직 / 입출력 / 화면 표시)한다.
4. 매직 넘버(1~4 등)를 의미 있는 상수/Enum으로 정리한다.
5. 이번 리팩토링 범위는 `python/assemble.py`로 한정한다. `java/assemble.java`, `cpp/assemble.cpp`는 이번 범위에서 다루지 않는다. `v2/*.java`는 목표 아키텍처(도메인/I/O 분리 + 테스트 가능한 구조)의 참고 예시로만 사용한다.

## 원칙 (CLAUDE.md 준수)

- 모든 단계는 **Explore → Plan → Action → Commit** 사이클을 따른다.
- 리팩토링 전에는 항상 **현재 동작을 고정하는 characterization test**를 pytest로 먼저 작성하고, 테스트가 통과하는 상태에서만 리팩토링을 시작한다.
- 리팩토링 후에는 동일한 테스트가 여전히 통과하는지 확인한 뒤에만 커밋한다.
- 각 단계는 독립적으로 커밋 가능한 작은 단위로 쪼갠다.

## 단계별 분해 (Plan_N.md)

- **Plan_1.md** — ✅ 완료. `python/assemble.py`에 대한 characterization test 22개 작성 (pytest, 리팩토링 없이 현재 동작만 고정).
- **Plan_2.md** — ✅ 완료. 매직 넘버 제거: 차량 타입/엔진/제동장치/조향장치 값을 상수(Enum 유사)로 정리. 동작 변경 없음.
- **Plan_3.md** — ✅ 완료. (기존 Plan_3 + Plan_4 병합) 전역 상태(`q0`~`q4`) 제거 → `CarSelections` 객체로 캡슐화하고,
  조합 검증 규칙(`is_valid_check`)을 그 객체의 메서드로 분리했다.
- **Plan_4.md** — ✅ 완료. 입출력(print/input/clear/delay)을 `ConsoleIO`/`TestableIO`로 추상화 (`v2`의
  `AssembleConsole` / `AssembleTestable` 구조에 대응). 테스트가 입력을 리스트로 주입하고 출력을 캡처하는
  방식으로 완전히 전환됨.
- **Plan_5.md** — ✅ 완료. 잔여 매직 넘버(`step = 0` → `CarType_Q`) 정리, 전체 회귀 검증(22개 테스트 +
  원본과의 12개 시나리오 바이트 단위 출력 비교) 완료.

각 Plan 문서는 실행 시점에 세부 태스크, 파일별 변경 범위, 테스트 코드, 커밋 단위를 구체적으로 기술했다.

## 최종 상태

`python/assemble.py`는 도메인(`CarSelections`)과 I/O(`ConsoleIO`/`TestableIO`)가 분리된 구조로 리팩토링되었으며,
원본과 동일한 출력/동작을 22개 characterization test와 수동 시나리오 비교로 검증했다. 이번 Entire_plan.md에서
정의한 python 범위의 리팩토링은 여기서 종료한다. `java/assemble.java`, `cpp/assemble.cpp`는 계획대로 이번
범위에서 다루지 않았다.
