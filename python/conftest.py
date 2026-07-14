import pytest

from assemble import TestableIO, main


@pytest.fixture
def run_main():
    """주어진 입력 시퀀스로 main()을 TestableIO와 함께 실행하고 출력 문자열을 반환한다."""

    def _run(inputs):
        io = TestableIO(inputs)
        main(io)
        return io.get_output()

    return _run
