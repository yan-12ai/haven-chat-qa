"""Page Object for the Haven Chat screen.

Tests talk to this class instead of using locators directly, so if the UI
changes, only this file needs updating.
"""
import json

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

STORAGE_KEY = "haven-chat:v1"


class ChatPage:
    # Locators
    INPUT = (By.ID, "chat-input")
    SEND_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Send message']")
    STOP_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Stop generating']")
    INPUT_HINT = (By.ID, "chat-input-hint")
    EMPTY_STATE_HEADING = (By.XPATH, "//h1[normalize-space()='How can I help with your home?']")
    SUGGESTION_BUTTONS = (By.CSS_SELECTOR, "main ul li button")
    USER_MESSAGES = (By.CSS_SELECTOR, "main div.bg-accent.text-white")
    ASSISTANT_MESSAGES = (By.CSS_SELECTOR, "main div.markdown")
    ERROR_ALERT = (By.CSS_SELECTOR, "main [role='alert']")
    TRY_AGAIN_BUTTON = (By.XPATH, "//main//button[normalize-space()='Try again']")
    REPLY_STOPPED = (By.XPATH, "//main//p[normalize-space()='Reply stopped']")
    HEADER_TITLE = (By.CSS_SELECTOR, "main header h2")
    SIDEBAR = (By.CSS_SELECTOR, "aside")
    SIDEBAR_NEW_CHAT = (By.XPATH, "//aside//button[normalize-space()='New chat']")
    SIDEBAR_CONVERSATIONS = (By.CSS_SELECTOR, "aside nav button[aria-current], aside nav li > button:first-child")
    SIDEBAR_DELETE_BUTTONS = (By.CSS_SELECTOR, "aside button[aria-label^='Delete']")
    SIDEBAR_EMPTY_TEXT = (By.XPATH, "//aside//p[normalize-space()='Your conversations will appear here.']")
    OPEN_SIDEBAR_BUTTON = (By.CSS_SELECTOR, "header button[aria-label='Open sidebar']")
    CLOSE_SIDEBAR_BUTTON = (By.CSS_SELECTOR, "div[role='dialog'] button[aria-label='Close sidebar']")
    MOBILE_DRAWER = (By.CSS_SELECTOR, "div[role='dialog'][aria-label='Conversations']")

    def __init__(self, driver, base_url, timeout=15):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    # ---------- navigation ----------
    def open(self):
        self.driver.get(self.base_url)
        self.wait.until(EC.visibility_of_element_located(self.INPUT))
        return self

    def reload(self):
        self.driver.refresh()
        self.wait.until(EC.visibility_of_element_located(self.INPUT))

    # ---------- actions ----------
    def type_message(self, text):
        box = self.driver.find_element(*self.INPUT)
        box.clear()
        box.send_keys(text)

    def set_message_fast(self, text):
        """Fill the box with long text instantly (send_keys is slow for 2,000 characters)."""
        self.driver.execute_script(
            """
            const box = document.getElementById('chat-input');
            const setter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set;
            setter.call(box, arguments[0]);
            box.dispatchEvent(new Event('input', { bubbles: true }));
            """,
            text,
        )

    def send_with_enter(self, text):
        self.type_message(text)
        self.driver.find_element(*self.INPUT).send_keys(Keys.ENTER)

    def send_with_button(self, text):
        self.type_message(text)
        self.driver.find_element(*self.SEND_BUTTON).click()

    def click_suggestion(self, index=0):
        self.driver.find_elements(*self.SUGGESTION_BUTTONS)[index].click()

    def click_stop(self):
        self.wait.until(EC.element_to_be_clickable(self.STOP_BUTTON)).click()

    def click_try_again(self):
        self.wait.until(EC.element_to_be_clickable(self.TRY_AGAIN_BUTTON)).click()

    def click_new_chat(self):
        self.driver.find_element(*self.SIDEBAR_NEW_CHAT).click()

    def delete_conversation(self, index=0):
        button = self.driver.find_elements(*self.SIDEBAR_DELETE_BUTTONS)[index]
        # The delete icon only appears on hover on desktop, so click it with JavaScript.
        self.driver.execute_script("arguments[0].click()", button)

    # ---------- waits ----------
    def wait_for_reply_to_start(self):
        self.wait.until(EC.visibility_of_element_located(self.STOP_BUTTON))

    def wait_for_reply_to_finish(self):
        self.wait.until(EC.invisibility_of_element_located(self.STOP_BUTTON))

    def wait_for_error(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR_ALERT))

    # ---------- reads ----------
    def input_value(self):
        return self.driver.find_element(*self.INPUT).get_attribute("value")

    def is_send_enabled(self):
        return self.driver.find_element(*self.SEND_BUTTON).is_enabled()

    def hint_text(self):
        return self.driver.find_element(*self.INPUT_HINT).text

    def user_messages(self):
        return [e.text for e in self.driver.find_elements(*self.USER_MESSAGES)]

    def assistant_messages(self):
        return [e.text for e in self.driver.find_elements(*self.ASSISTANT_MESSAGES)]

    def header_title(self):
        return self.driver.find_element(*self.HEADER_TITLE).text

    def is_empty_state_shown(self):
        return len(self.driver.find_elements(*self.EMPTY_STATE_HEADING)) > 0

    def conversation_count(self):
        return len(self.driver.find_elements(*self.SIDEBAR_DELETE_BUTTONS))

    def saved_state(self):
        """What the app has saved in the browser's localStorage."""
        raw = self.driver.execute_script("return localStorage.getItem(arguments[0])", STORAGE_KEY)
        return json.loads(raw) if raw else None

    def has_horizontal_scroll(self):
        return self.driver.execute_script(
            "return document.documentElement.scrollWidth > document.documentElement.clientWidth"
        )
