"""Sidebar conversations: titles, new chat, switching, deleting, and saving history across reloads."""
import pytest

pytestmark = pytest.mark.regression


def test_tc16_conversation_title_from_first_message(chat):
    """TC-16: The chat is named after the first message, in the header and the sidebar."""
    chat.send_with_enter("Can I book a viewing this week?")
    chat.wait_for_reply_to_finish()

    assert chat.header_title() == "Can I book a viewing this week?"
    assert chat.conversation_count() == 1


def test_tc17_long_title_is_shortened(chat):
    """TC-17: Long first messages are cut to 42 characters with '…'."""
    chat.send_with_enter("I am looking for a 2 BHK flat in Baner close to the IT park with parking")
    chat.wait_for_reply_to_finish()

    title = chat.header_title()
    assert title.endswith("…")
    assert len(title) <= 43


def test_tc18_new_chat_does_not_pile_up_empty_chats(chat):
    """TC-18: Clicking New chat twice creates only one empty chat."""
    chat.send_with_enter("Can I book a viewing?")
    chat.wait_for_reply_to_finish()
    chat.click_new_chat()
    chat.click_new_chat()

    assert chat.is_empty_state_shown()
    assert len(chat.saved_state()["conversations"]) == 2


def test_tc19_switching_between_conversations(chat):
    """TC-19: Each conversation keeps its own messages when you switch between them."""
    chat.send_with_enter("Can I book a viewing?")
    chat.wait_for_reply_to_finish()
    chat.click_new_chat()
    chat.send_with_enter("My geyser has stopped working")
    chat.wait_for_reply_to_finish()

    first_chat = chat.driver.find_element(
        "xpath", "//aside//nav//button[.//span[normalize-space()='Can I book a viewing?']]"
    )
    first_chat.click()
    assert chat.user_messages() == ["Can I book a viewing?"]


def test_tc20_delete_conversation(chat):
    """TC-20: Deleting the only conversation empties the sidebar."""
    chat.send_with_enter("Can I book a viewing?")
    chat.wait_for_reply_to_finish()
    chat.delete_conversation(0)

    assert chat.conversation_count() == 0
    assert chat.driver.find_elements(*chat.SIDEBAR_EMPTY_TEXT)


def test_tc21_history_saved_after_reload(chat):
    """TC-21: A finished conversation is still there after reloading the page."""
    chat.send_with_enter("Can I book a viewing?")
    chat.wait_for_reply_to_finish()
    chat.reload()

    assert chat.user_messages() == ["Can I book a viewing?"]
    assert len(chat.assistant_messages()) == 1


@pytest.mark.xfail(reason="BUG-001: message is lost if the page is reloaded while Haven is replying")
def test_tc22_message_kept_if_page_reloaded_during_reply(chat):
    """TC-22: If the user reloads while a reply is streaming, their question should not disappear."""
    chat.send_with_enter("Can I book a viewing?")
    chat.wait_for_reply_to_finish()
    chat.send_with_enter("What documents do I need for the rent agreement?")
    chat.wait_for_reply_to_start()
    chat.reload()

    assert "What documents do I need for the rent agreement?" in chat.user_messages()
