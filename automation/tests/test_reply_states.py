"""Reply states: stopping a reply, error + retry, and blocking a second send while a reply is streaming."""
import pytest

pytestmark = pytest.mark.regression


def test_tc13_stop_button_stops_reply(chat):
    """TC-13: Stop ends the reply early and shows 'Reply stopped'."""
    chat.send_with_enter("How does deposit protection work?")
    chat.wait_for_reply_to_start()
    chat.click_stop()

    chat.wait.until(lambda d: d.find_elements(*chat.REPLY_STOPPED))
    assert chat.is_send_enabled() is False  # input is empty again, so Send stays disabled


def test_tc14_error_shown_and_retry_succeeds(chat):
    """TC-14: A failed reply shows an error with 'Try again', and retrying works.

    The demo app fails on purpose when the message contains 'simulate error'.
    """
    chat.send_with_enter("simulate error")
    alert = chat.wait_for_error()
    assert "Try again" in alert.text

    chat.click_try_again()
    chat.wait_for_reply_to_finish()
    assert not chat.driver.find_elements(*chat.ERROR_ALERT)
    assert "still available" in chat.assistant_messages()[-1]


def test_tc15_cannot_send_second_message_while_streaming(chat):
    """TC-15: While a reply is streaming, Enter does not send another message; the typed text is kept."""
    chat.send_with_enter("Show me 2 BHK flats to rent under ₹30,000")
    chat.wait_for_reply_to_start()
    chat.send_with_enter("second question")

    assert chat.user_messages() == ["Show me 2 BHK flats to rent under ₹30,000"]
    assert chat.input_value() == "second question"
