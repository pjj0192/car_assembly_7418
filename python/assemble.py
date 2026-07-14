import time
import sys

CLEAR_SCREEN = "\033[H\033[2J"

CarType_Q = 0
Engine_Q = 1
brakeSystem_Q = 2
SteeringSystem_Q = 3
Run_Test = 4

SEDAN = 1
SUV = 2
TRUCK = 3

GM = 1
TOYOTA = 2
WIA = 3

MANDO = 1
CONTINENTAL = 2
BOSCH_B = 3

BOSCH_S = 1
MOBIS = 2

BROKEN_ENGINE = 4
ACTION_RUN = 1
ACTION_TEST = 2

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

def delay(ms):
    t = ms / 1000.0
    time.sleep(t)

def clear():
    sys.stdout.write(CLEAR_SCREEN)
    sys.stdout.flush()

def show_menu(step):
    clear()
    if step == CarType_Q:
        print("        ______________")
        print("       /|            |")
        print("  ____/_|_____________|____")
        print(" |                      O  |")
        print(" '-(@)----------------(@)--'")
        print("===============================")
        print("어떤 차량 타입을 선택할까요?")
        print("1. Sedan")
        print("2. SUV")
        print("3. Truck")
    elif step == Engine_Q:
        print("어떤 엔진을 탑재할까요?")
        print("0. 뒤로가기")
        print("1. GM")
        print("2. TOYOTA")
        print("3. WIA")
        print("4. 고장난 엔진")
    elif step == brakeSystem_Q:
        print("어떤 제동장치를 선택할까요?")
        print("0. 뒤로가기")
        print("1. MANDO")
        print("2. CONTINENTAL")
        print("3. BOSCH")
    elif step == SteeringSystem_Q:
        print("어떤 조향장치를 선택할까요?")
        print("0. 뒤로가기")
        print("1. BOSCH")
        print("2. MOBIS")
    elif step == Run_Test:
        print("멋진 차량이 완성되었습니다.")
        print("0. 처음 화면으로 돌아가기")
        print("1. RUN")
        print("2. Test")
    print("===============================")

def is_valid_range(step, ans):
    if step == CarType_Q:
        if ans < SEDAN or ans > TRUCK:
            print("ERROR :: 차량 타입은 1 ~ 3 범위만 선택 가능")
            return False
    if step == Engine_Q:
        if ans < 0 or ans > BROKEN_ENGINE:
            print("ERROR :: 엔진은 1 ~ 4 범위만 선택 가능")
            return False
    if step == brakeSystem_Q:
        if ans < 0 or ans > BOSCH_B:
            print("ERROR :: 제동장치는 1 ~ 3 범위만 선택 가능")
            return False
    if step == SteeringSystem_Q:
        if ans < 0 or ans > MOBIS:
            print("ERROR :: 조향장치는 1 ~ 2 범위만 선택 가능")
            return False
    if step == Run_Test:
        if ans < 0 or ans > ACTION_TEST:
            print("ERROR :: Run 또는 Test 중 하나를 선택 필요")
            return False
    return True

def select_car_type(selections, a):
    selections.car_type = a
    if a == SEDAN:
        print("차량 타입으로 Sedan을 선택하셨습니다.")
    elif a == SUV:
        print("차량 타입으로 SUV을 선택하셨습니다.")
    elif a == TRUCK:
        print("차량 타입으로 Truck을 선택하셨습니다.")

def select_engine(selections, a):
    selections.engine = a
    if a == GM:
        print("GM 엔진을 선택하셨습니다.")
    elif a == TOYOTA:
        print("TOYOTA 엔진을 선택하셨습니다.")
    elif a == WIA:
        print("WIA 엔진을 선택하셨습니다.")
    elif a == BROKEN_ENGINE:
        print("고장난 엔진을 선택하셨습니다.")

def select_brake(selections, a):
    selections.brake = a
    if a == MANDO:
        print("MANDO 제동장치를 선택하셨습니다.")
    elif a == CONTINENTAL:
        print("CONTINENTAL 제동장치를 선택하셨습니다.")
    elif a == BOSCH_B:
        print("BOSCH 제동장치를 선택하셨습니다.")

def select_steering(selections, a):
    selections.steering = a
    if a == BOSCH_S:
        print("BOSCH 조향장치를 선택하셨습니다.")
    elif a == MOBIS:
        print("MOBIS 조향장치를 선택하셨습니다.")

def run_produced_car(selections):
    if not selections.is_valid_check():
        print("자동차가 동작되지 않습니다")
        return
    if selections.engine == BROKEN_ENGINE:
        print("엔진이 고장나있습니다.")
        print("자동차가 움직이지 않습니다.")
        return

    if selections.car_type == SEDAN:
        print("Car Type : Sedan")
    elif selections.car_type == SUV:
        print("Car Type : SUV")
    elif selections.car_type == TRUCK:
        print("Car Type : Truck")

    if selections.engine == GM:
        print("Engine   : GM")
    elif selections.engine == TOYOTA:
        print("Engine   : TOYOTA")
    elif selections.engine == WIA:
        print("Engine   : WIA")

    if selections.brake == MANDO:
        print("Brake    : Mando")
    elif selections.brake == CONTINENTAL:
        print("Brake    : Continental")
    elif selections.brake == BOSCH_B:
        print("Brake    : Bosch")

    if selections.steering == BOSCH_S:
        print("Steering : Bosch")
    elif selections.steering == MOBIS:
        print("Steering : Mobis")

    print("자동차가 동작됩니다.")

def test_produced_car(selections):
    if selections.car_type == SEDAN and selections.brake == CONTINENTAL:
        print("FAIL\nSedan에는 Continental제동장치 사용 불가")
    elif selections.car_type == SUV and selections.engine == TOYOTA:
        print("FAIL\nSUV에는 TOYOTA엔진 사용 불가")
    elif selections.car_type == TRUCK and selections.engine == WIA:
        print("FAIL\nTruck에는 WIA엔진 사용 불가")
    elif selections.car_type == TRUCK and selections.brake == MANDO:
        print("FAIL\nTruck에는 Mando제동장치 사용 불가")
    elif selections.brake == BOSCH_B and selections.steering != BOSCH_S:
        print("FAIL\nBosch제동장치에는 Bosch조향장치 이외 사용 불가")
    else:
        print("PASS")

def main():
    step = 0
    selections = CarSelections()
    while True:
        show_menu(step)
        buf = input("INPUT > ").strip()

        if buf == "exit":
            print("바이바이")
            break

        try:
            ans = int(buf)
        except:
            print("ERROR :: 숫자만 입력 가능")
            delay(800)
            continue

        if not is_valid_range(step, ans):
            delay(800)
            continue

        if ans == 0:
            if step == Run_Test:
                step = CarType_Q
            elif step > CarType_Q:
                step = step - 1
            continue

        if step == CarType_Q:
            select_car_type(selections, ans)
            delay(800)
            step = Engine_Q
        elif step == Engine_Q:
            select_engine(selections, ans)
            delay(800)
            step = brakeSystem_Q
        elif step == brakeSystem_Q:
            select_brake(selections, ans)
            delay(800)
            step = SteeringSystem_Q
        elif step == SteeringSystem_Q:
            select_steering(selections, ans)
            delay(800)
            step = Run_Test
        elif step == Run_Test:
            if ans == ACTION_RUN:
                run_produced_car(selections)
                delay(2000)
            elif ans == ACTION_TEST:
                print("Test...")
                delay(1500)
                test_produced_car(selections)
                delay(2000)

if __name__ == "__main__":
    main()
