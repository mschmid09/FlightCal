import runpy
from pathlib import Path

import pytest

from core import get_flight
from tests.test_core import MOCK_FLIGHT_DATA


APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


def test_flight_selection_survives_a_different_app_instance(monkeypatch, mocker):
    monkeypatch.setenv("VERCEL", "1")
    monkeypatch.setenv("SECRET_KEY", "test-only-session-key")
    mocker.patch("core.f.get_flight_for_date", return_value=[MOCK_FLIGHT_DATA])
    flight = get_flight("SQ327", "2024-10-23")
    mocker.patch("core.get_flight", return_value=flight)
    first_app = runpy.run_path(str(APP_PATH))["app"]
    second_app = runpy.run_path(str(APP_PATH))["app"]
    first_client = first_app.test_client()
    second_client = second_app.test_client()

    response = first_client.post(
        "/create_event",
        data={"flight_number": "SQ327", "flight_date": "2024-10-23"},
    )
    assert response.status_code == 200
    cookie = first_client.get_cookie("session")
    assert cookie is not None
    second_client.set_cookie("session", cookie.value)

    response = second_client.post("/create_event/0")
    assert response.status_code == 200
    assert b"BEGIN:VEVENT" in response.data
    assert b"SQ327" in response.data
    assert "SQ327.ics" in response.headers["Content-Disposition"]


def test_vercel_requires_a_session_secret(monkeypatch):
    monkeypatch.setenv("VERCEL", "1")
    monkeypatch.delenv("SECRET_KEY", raising=False)

    with pytest.raises(RuntimeError, match="Set SECRET_KEY"):
        runpy.run_path(str(APP_PATH))
