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
        pass  # 테스트에서는 화면 지우기 안 함

    def delay(self, ms):
        pass  # 테스트에서는 delay 안 함

    def get_output(self):
        return "".join(self._output)

def show_menu(io, step):
    io.clear()
    if step == CarType_Q:
        io.println("        ______________")
        io.println("       /|            |")
        io.println("  ____/_|_____________|____")
        io.println(" |                      O  |")
        io.println(" '-(@)----------------(@)--'")
        io.println("===============================")
        io.println("어떤 차량 타입을 선택할까요?")
        io.println("1. Sedan")
        io.println("2. SUV")
        io.println("3. Truck")
    elif step == Engine_Q:
        io.println("어떤 엔진을 탑재할까요?")
        io.println("0. 뒤로가기")
        io.println("1. GM")
        io.println("2. TOYOTA")
        io.println("3. WIA")
        io.println("4. 고장난 엔진")
    elif step == brakeSystem_Q:
        io.println("어떤 제동장치를 선택할까요?")
        io.println("0. 뒤로가기")
        io.println("1. MANDO")
        io.println("2. CONTINENTAL")
        io.println("3. BOSCH")
    elif step == SteeringSystem_Q:
        io.println("어떤 조향장치를 선택할까요?")
        io.println("0. 뒤로가기")
        io.println("1. BOSCH")
        io.println("2. MOBIS")
    elif step == Run_Test:
        io.println("멋진 차량이 완성되었습니다.")
        io.println("0. 처음 화면으로 돌아가기")
        io.println("1. RUN")
        io.println("2. Test")
    io.println("===============================")

def is_valid_range(io, step, ans):
    if step == CarType_Q:
        if ans < SEDAN or ans > TRUCK:
            io.println("ERROR :: 차량 타입은 1 ~ 3 범위만 선택 가능")
            return False
    if step == Engine_Q:
        if ans < 0 or ans > BROKEN_ENGINE:
            io.println("ERROR :: 엔진은 1 ~ 4 범위만 선택 가능")
            return False
    if step == brakeSystem_Q:
        if ans < 0 or ans > BOSCH_B:
            io.println("ERROR :: 제동장치는 1 ~ 3 범위만 선택 가능")
            return False
    if step == SteeringSystem_Q:
        if ans < 0 or ans > MOBIS:
            io.println("ERROR :: 조향장치는 1 ~ 2 범위만 선택 가능")
            return False
    if step == Run_Test:
        if ans < 0 or ans > ACTION_TEST:
            io.println("ERROR :: Run 또는 Test 중 하나를 선택 필요")
            return False
    return True

def select_car_type(io, selections, a):
    selections.car_type = a
    if a == SEDAN:
        io.println("차량 타입으로 Sedan을 선택하셨습니다.")
    elif a == SUV:
        io.println("차량 타입으로 SUV을 선택하셨습니다.")
    elif a == TRUCK:
        io.println("차량 타입으로 Truck을 선택하셨습니다.")

def select_engine(io, selections, a):
    selections.engine = a
    if a == GM:
        io.println("GM 엔진을 선택하셨습니다.")
    elif a == TOYOTA:
        io.println("TOYOTA 엔진을 선택하셨습니다.")
    elif a == WIA:
        io.println("WIA 엔진을 선택하셨습니다.")
    elif a == BROKEN_ENGINE:
        io.println("고장난 엔진을 선택하셨습니다.")

def select_brake(io, selections, a):
    selections.brake = a
    if a == MANDO:
        io.println("MANDO 제동장치를 선택하셨습니다.")
    elif a == CONTINENTAL:
        io.println("CONTINENTAL 제동장치를 선택하셨습니다.")
    elif a == BOSCH_B:
        io.println("BOSCH 제동장치를 선택하셨습니다.")

def select_steering(io, selections, a):
    selections.steering = a
    if a == BOSCH_S:
        io.println("BOSCH 조향장치를 선택하셨습니다.")
    elif a == MOBIS:
        io.println("MOBIS 조향장치를 선택하셨습니다.")

def run_produced_car(io, selections):
    if not selections.is_valid_check():
        io.println("자동차가 동작되지 않습니다")
        return
    if selections.engine == BROKEN_ENGINE:
        io.println("엔진이 고장나있습니다.")
        io.println("자동차가 움직이지 않습니다.")
        return

    if selections.car_type == SEDAN:
        io.println("Car Type : Sedan")
    elif selections.car_type == SUV:
        io.println("Car Type : SUV")
    elif selections.car_type == TRUCK:
        io.println("Car Type : Truck")

    if selections.engine == GM:
        io.println("Engine   : GM")
    elif selections.engine == TOYOTA:
        io.println("Engine   : TOYOTA")
    elif selections.engine == WIA:
        io.println("Engine   : WIA")

    if selections.brake == MANDO:
        io.println("Brake    : Mando")
    elif selections.brake == CONTINENTAL:
        io.println("Brake    : Continental")
    elif selections.brake == BOSCH_B:
        io.println("Brake    : Bosch")

    if selections.steering == BOSCH_S:
        io.println("Steering : Bosch")
    elif selections.steering == MOBIS:
        io.println("Steering : Mobis")

    io.println("자동차가 동작됩니다.")

def test_produced_car(io, selections):
    if selections.car_type == SEDAN and selections.brake == CONTINENTAL:
        io.println("FAIL\nSedan에는 Continental제동장치 사용 불가")
    elif selections.car_type == SUV and selections.engine == TOYOTA:
        io.println("FAIL\nSUV에는 TOYOTA엔진 사용 불가")
    elif selections.car_type == TRUCK and selections.engine == WIA:
        io.println("FAIL\nTruck에는 WIA엔진 사용 불가")
    elif selections.car_type == TRUCK and selections.brake == MANDO:
        io.println("FAIL\nTruck에는 Mando제동장치 사용 불가")
    elif selections.brake == BOSCH_B and selections.steering != BOSCH_S:
        io.println("FAIL\nBosch제동장치에는 Bosch조향장치 이외 사용 불가")
    else:
        io.println("PASS")

def main(io):
    step = CarType_Q
    selections = CarSelections()
    while True:
        show_menu(io, step)
        buf = io.read_line()

        if buf is None:
            break

        buf = buf.strip()

        if buf == "exit":
            io.println("바이바이")
            break

        try:
            ans = int(buf)
        except:
            io.println("ERROR :: 숫자만 입력 가능")
            io.delay(800)
            continue

        if not is_valid_range(io, step, ans):
            io.delay(800)
            continue

        if ans == 0:
            if step == Run_Test:
                step = CarType_Q
            elif step > CarType_Q:
                step = step - 1
            continue

        if step == CarType_Q:
            select_car_type(io, selections, ans)
            io.delay(800)
            step = Engine_Q
        elif step == Engine_Q:
            select_engine(io, selections, ans)
            io.delay(800)
            step = brakeSystem_Q
        elif step == brakeSystem_Q:
            select_brake(io, selections, ans)
            io.delay(800)
            step = SteeringSystem_Q
        elif step == SteeringSystem_Q:
            select_steering(io, selections, ans)
            io.delay(800)
            step = Run_Test
        elif step == Run_Test:
            if ans == ACTION_RUN:
                run_produced_car(io, selections)
                io.delay(2000)
            elif ans == ACTION_TEST:
                io.println("Test...")
                io.delay(1500)
                test_produced_car(io, selections)
                io.delay(2000)

if __name__ == "__main__":
    main(ConsoleIO())
