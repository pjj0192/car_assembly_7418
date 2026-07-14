# -*- coding: utf-8 -*-
"""python/assemble.py의 현재 동작을 고정하는 characterization test.

리팩토링 전 기준선(baseline)이며, 이 파일은 assemble.py를 수정하지 않고
현재 동작만 검증한다. (Entire_plan.md / Plan_1.md 참고)
"""


# --- A. 입력 유효성 검증 (is_valid_range) ---------------------------------

def test_car_type_out_of_range_low(run_main):
    out = run_main(["0", "1", "1", "1", "1", "2"])
    assert "ERROR :: 차량 타입은 1 ~ 3 범위만 선택 가능" in out


def test_car_type_out_of_range_high(run_main):
    out = run_main(["4", "1", "1", "1", "1", "2"])
    assert "ERROR :: 차량 타입은 1 ~ 3 범위만 선택 가능" in out


def test_engine_out_of_range(run_main):
    out = run_main(["1", "5", "1", "1", "1", "2"])
    assert "ERROR :: 엔진은 1 ~ 4 범위만 선택 가능" in out


def test_engine_out_of_range_negative(run_main):
    out = run_main(["1", "-1", "1", "1", "1", "2"])
    assert "ERROR :: 엔진은 1 ~ 4 범위만 선택 가능" in out


def test_brake_out_of_range(run_main):
    out = run_main(["1", "1", "4", "1", "1", "2"])
    assert "ERROR :: 제동장치는 1 ~ 3 범위만 선택 가능" in out


def test_steering_out_of_range(run_main):
    out = run_main(["1", "1", "1", "3", "1", "2"])
    assert "ERROR :: 조향장치는 1 ~ 2 범위만 선택 가능" in out


def test_run_test_step_out_of_range(run_main):
    out = run_main(["1", "1", "1", "1", "3"])
    assert "ERROR :: Run 또는 Test 중 하나를 선택 필요" in out


def test_non_numeric_input(run_main):
    out = run_main(["abc", "1", "1", "1", "1", "2"])
    assert "ERROR :: 숫자만 입력 가능" in out


# --- B. 화면 흐름 (네비게이션) ---------------------------------------------

def test_back_navigation_from_engine_to_car_type(run_main):
    # 엔진 단계에서 0 입력 -> 차량 타입 단계로 복귀 -> 다시 진행
    out = run_main(["1", "0", "2", "1", "1", "1", "2"])
    assert "차량 타입으로 Sedan을 선택하셨습니다." in out
    assert "차량 타입으로 SUV을 선택하셨습니다." in out


def test_back_navigation_from_run_test_to_start(run_main):
    out = run_main(["1", "1", "1", "1", "0", "1", "1", "1", "1", "2"])
    # 완성 화면에서 0 -> 처음 화면으로. 이후 다시 처음부터 진행.
    assert out.count("어떤 차량 타입을 선택할까요?") >= 2


def test_exit(run_main):
    out = run_main(["exit"])
    assert "바이바이" in out


# --- C. 제한조건 (조합 규칙) ------------------------------------------------

def test_sedan_continental_fail(run_main):
    out = run_main(["1", "1", "2", "1", "2"])
    assert "FAIL" in out
    assert "Sedan에는 Continental제동장치 사용 불가" in out


def test_suv_toyota_fail(run_main):
    out = run_main(["2", "2", "1", "1", "2"])
    assert "FAIL" in out
    assert "SUV에는 TOYOTA엔진 사용 불가" in out


def test_truck_wia_fail(run_main):
    out = run_main(["3", "3", "2", "1", "2"])
    assert "FAIL" in out
    assert "Truck에는 WIA엔진 사용 불가" in out


def test_truck_mando_fail(run_main):
    out = run_main(["3", "1", "1", "1", "2"])
    assert "FAIL" in out
    assert "Truck에는 Mando제동장치 사용 불가" in out


def test_bosch_brake_requires_bosch_steering_fail(run_main):
    out = run_main(["1", "1", "3", "2", "2"])
    assert "FAIL" in out
    assert "Bosch제동장치에는 Bosch조향장치 이외 사용 불가" in out


def test_valid_combination_pass(run_main):
    out = run_main(["1", "1", "1", "1", "2"])
    assert "PASS" in out


# --- D. RUN 동작 (run_produced_car) ---------------------------------------

def test_run_with_invalid_combination(run_main):
    out = run_main(["1", "1", "2", "1", "1"])
    assert "자동차가 동작되지 않습니다" in out
    assert "Car Type" not in out


def test_run_with_broken_engine(run_main):
    out = run_main(["1", "4", "1", "1", "1"])
    assert "엔진이 고장나있습니다." in out
    assert "자동차가 움직이지 않습니다." in out


def test_run_with_valid_combination(run_main):
    out = run_main(["1", "1", "1", "1", "1"])
    assert "Car Type : Sedan" in out
    assert "Engine   : GM" in out
    assert "Brake    : Mando" in out
    assert "Steering : Bosch" in out
    assert "자동차가 동작됩니다." in out


# --- E. 전체 시나리오 (end-to-end) ------------------------------------------

def test_full_scenario_run(run_main):
    out = run_main(["2", "1", "2", "2", "1"])
    assert "차량 타입으로 SUV을 선택하셨습니다." in out
    assert "GM 엔진을 선택하셨습니다." in out
    assert "CONTINENTAL 제동장치를 선택하셨습니다." in out
    assert "MOBIS 조향장치를 선택하셨습니다." in out
    assert "자동차가 동작됩니다." in out


def test_full_scenario_with_back_navigation(run_main):
    # SUV 선택 후 잘못 생각해서 뒤로가기, Sedan으로 변경 후 정상 진행
    out = run_main(["2", "0", "1", "1", "1", "1", "1"])
    assert "차량 타입으로 Sedan을 선택하셨습니다." in out
    assert "Car Type : Sedan" in out
    assert "자동차가 동작됩니다." in out
