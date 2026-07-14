import importlib

import pytest

import assemble


@pytest.fixture
def app(monkeypatch):
    """assemble 모듈을 매 테스트마다 리로드하여 전역 상태(q0~q4)를 초기화하고,
    delay()를 no-op으로 patch한 뒤 모듈을 반환한다."""
    module = importlib.reload(assemble)
    monkeypatch.setattr(module, "delay", lambda ms: None)
    return module


def make_input_stub(inputs):
    """input()을 대체할 stub. 리스트가 소진되면 'exit'를 반환해 무한루프를 방지한다."""
    iterator = iter(inputs)

    def fake_input(prompt=""):
        try:
            return next(iterator)
        except StopIteration:
            return "exit"

    return fake_input


@pytest.fixture
def run_main(app, monkeypatch, capsys):
    """주어진 입력 시퀀스로 app.main()을 실행하고 표준출력을 문자열로 반환한다."""

    def _run(inputs):
        monkeypatch.setattr("builtins.input", make_input_stub(inputs))
        app.main()
        return capsys.readouterr().out

    return _run
