"""Input validation: empty input, the 2,000-character limit (boundary values) and unsafe text."""
import pytest

pytestmark = pytest.mark.regression

LIMIT = 2000


def test_tc05_send_disabled_when_input_empty(chat):
    """TC-05: Send is disabled before anything is typed."""
    assert not chat.is_send_enabled()


def test_tc06_send_disabled_for_spaces_only(chat):
    """TC-06: A message of only spaces can't be sent."""
    chat.type_message("     ")
    assert not chat.is_send_enabled()


@pytest.mark.parametrize(
    "length, can_send",
    [
        (LIMIT - 1, True),   # just under the limit
        (LIMIT, True),       # exactly at the limit
        (LIMIT + 1, False),  # just over the limit
    ],
)
def test_tc07_message_length_boundary(chat, length, can_send):
    """TC-07: Boundary value analysis on the 2,000-character limit."""
    chat.set_message_fast("a" * length)
    assert chat.is_send_enabled() is can_send


def test_tc08_counter_shown_when_over_limit(chat):
    """TC-08: Going over the limit shows a character counter."""
    chat.set_message_fast("a" * (LIMIT + 1))
    assert "2,001 / 2,000" in chat.hint_text()


def test_tc09_counter_hidden_for_short_message(chat):
    """TC-09: The counter only appears near the limit (above 80%, i.e. 1,600 characters)."""
    chat.set_message_fast("a" * 1600)
    assert "/ 2,000" not in chat.hint_text()
    chat.set_message_fast("a" * 1601)
    assert "1,601 / 2,000" in chat.hint_text()


def test_tc10_shift_enter_adds_new_line(chat):
    """TC-10: Shift+Enter adds a new line instead of sending."""
    from selenium.webdriver.common.keys import Keys

    box = chat.driver.find_element(*chat.INPUT)
    box.send_keys("line one", Keys.SHIFT, Keys.ENTER, Keys.SHIFT, "line two")
    assert chat.input_value() == "line one\nline two"
    assert chat.user_messages() == []


def test_tc11_html_in_message_is_shown_as_text(chat):
    """TC-11 (security): HTML/script typed by the user is shown as plain text, not run."""
    payload = "<img src=x onerror=alert('xss')>"
    chat.send_with_enter(payload)
    chat.wait_for_reply_to_finish()

    assert chat.user_messages() == [payload]
    # If the script had run, a browser alert would be open and this would fail.
    assert chat.driver.execute_script("return document.querySelectorAll('main img[src=\"x\"]').length") == 0


def test_tc12_leading_and_trailing_spaces_are_trimmed(chat):
    """TC-12: Extra spaces around the message are removed before sending."""
    chat.send_with_enter("   Can I book a viewing?   ")
    chat.wait_for_reply_to_finish()
    assert chat.user_messages() == ["Can I book a viewing?"]
