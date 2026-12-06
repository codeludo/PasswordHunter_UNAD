import pytest

from models.juego_cazador import JuegoCazador
from models.cofre.cofre_maldito import CofreMaldito
from exceptions.errors import NotNumericalDataError

def test_process_valid_password():
    valid_password = "abc123A8?"
    juego = JuegoCazador()
    juego.process_password(valid_password)
    assert juego.score in [10, 25, 50], "Score should be one of the expected values"

def test_process_invalid_password():
    invalid_password = "abc"
    juego = JuegoCazador()
    cofre = juego.process_password(invalid_password)
    assert juego.score == -20, "Score should be -20 for an invalid password"
    assert isinstance(cofre, CofreMaldito), "The cofre should be of type CofreMaldito for an invalid password"


def test_get_length_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "12")
    juego = JuegoCazador()
    pwd_length = juego.get_length()
    assert pwd_length == 12

def test_get_length_invalid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "abc")
    juego = JuegoCazador()

    with pytest.raises(NotNumericalDataError):
        juego.get_length()

def test_game(monkeypatch):
    inputs = iter(["abc", "-1", "79", "n"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    juego = JuegoCazador()
    juego.game()
    assert juego.rounds == 1

def test_game_valid_boundary(monkeypatch):
    inputs = iter(["100", "y"] * 199 + ["100", "n"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    monkeypatch.setattr("random.random", lambda: 0.99)

    juego = JuegoCazador()
    juego.game()
    assert juego.rounds == 200
    assert len(juego.cofres) == 200
    assert isinstance(juego.cofres[199], CofreMaldito)
