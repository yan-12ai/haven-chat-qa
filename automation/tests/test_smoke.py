"""Smoke tests: is the app up, and does the main flow (ask a question, get a reply) work?"""
import pytest

pytestmark = pytest.mark.smoke


def test_tc01_page_loads_with_empty_state(chat):
    """TC-01: Opening the app shows the welcome screen and four suggested prompts."""
    assert "Haven" in chat.driver.title
    assert chat.is_empty_state_shown()
    assert len(chat.driver.find_elements(*chat.SUGGESTION_BUTTONS)) == 4
    assert chat.header_title() == "New chat"


def test_tc02_send_message_with_enter_gets_reply(chat):
    """TC-02: Typing a question and pressing Enter shows it and streams back a reply."""
    chat.send_with_enter("Can I book a viewing this week?")
    chat.wait_for_reply_to_finish()

    assert chat.user_messages() == ["Can I book a viewing this week?"]
    assert "viewing" in chat.assistant_messages()[0].lower()
    assert chat.input_value() == ""


def test_tc03_send_message_with_button(chat):
    """TC-03: The Send button works as well as the Enter key."""
    chat.send_with_button("My geyser has stopped working")
    chat.wait_for_reply_to_finish()

    assert chat.user_messages() == ["My geyser has stopped working"]
    assert len(chat.assistant_messages()) == 1


def test_tc04_suggested_prompt_starts_a_chat(chat):
    """TC-04: Clicking a suggestion sends that prompt and hides the welcome screen."""
    chat.click_suggestion(0)
    chat.wait_for_reply_to_finish()

    assert chat.user_messages() == ["Show me 2 BHK flats to rent under ₹30,000"]
    assert not chat.is_empty_state_shown()
