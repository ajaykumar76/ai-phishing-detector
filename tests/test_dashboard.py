from pathlib import Path
from streamlit.testing.v1 import AppTest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DASHBOARD = str(PROJECT_ROOT / "app" / "dashboard.py")


def test_dashboard_loads_without_exceptions():
    at = AppTest.from_file(DASHBOARD).run(timeout=15)

    assert not at.exception


def test_dashboard_displays_three_tabs():
    at = AppTest.from_file(DASHBOARD).run()

    assert len(at.tabs) == 3


def test_empty_email_input_shows_error():
    at = AppTest.from_file(DASHBOARD).run()

    at.button(key="analyse_email").click().run()

    assert any(
        "Please enter email text first." in element.value
        for element in at.error
    )


def test_empty_url_input_shows_error():
    at = AppTest.from_file(DASHBOARD).run()

    at.button(key="analyse_url").click().run()

    assert any(
        "Please enter a URL first." in element.value
        for element in at.error
    )


def test_email_analysis_displays_probabilities():
    at = AppTest.from_file(DASHBOARD).run()

    at.text_area[0].set_value(
        "Congratulations! You have won a prize. "
        "Click here to claim your reward!"
    )

    at.button(key="analyse_email").click().run()

    assert not at.exception
    assert len(at.metric) == 2


def test_url_analysis_displays_probabilities():
    at = AppTest.from_file(DASHBOARD).run()

    at.text_input[0].set_value("https://www.google.com")

    at.button(key="analyse_url").click().run()

    assert not at.exception
    assert len(at.metric) == 2
