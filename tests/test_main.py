from app.main import main


def test_main():
    assert True  # Sample test


def test_main_prints_greeting(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt: "Ada")
    main()
    assert capsys.readouterr().out == "Hello, Ada!\n"


def test_main_asks_for_name(monkeypatch):
    prompts = []

    def fake_input(prompt):
        prompts.append(prompt)
        return "Ada"

    monkeypatch.setattr("builtins.input", fake_input)
    main()
    assert prompts == ["Enter your name: "]
