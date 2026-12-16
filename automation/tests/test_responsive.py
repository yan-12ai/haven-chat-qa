"""Mobile layout checks at a phone screen size (390 x 844)."""
import pytest
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from conftest import MOBILE_SIZE

pytestmark = pytest.mark.regression


@pytest.fixture
def mobile_chat(chat):
    chat.driver.set_window_size(*MOBILE_SIZE)
    return chat


def test_tc23_sidebar_hidden_on_mobile(mobile_chat):
    """TC-23: On a phone the sidebar is hidden and a menu button is shown instead."""
    assert not mobile_chat.driver.find_element(*mobile_chat.SIDEBAR).is_displayed()
    assert mobile_chat.driver.find_element(*mobile_chat.OPEN_SIDEBAR_BUTTON).is_displayed()


def test_tc24_mobile_drawer_opens_and_closes_with_escape(mobile_chat):
    """TC-24: The menu button opens the conversations drawer, and Escape closes it."""
    driver = mobile_chat.driver
    driver.find_element(*mobile_chat.OPEN_SIDEBAR_BUTTON).click()
    drawer = driver.find_element(*mobile_chat.MOBILE_DRAWER)
    mobile_chat.wait.until(lambda d: drawer.get_dom_attribute("inert") is None)

    driver.switch_to.active_element.send_keys(Keys.ESCAPE)
    mobile_chat.wait.until(lambda d: drawer.get_dom_attribute("inert") is not None)


def test_tc25_long_word_does_not_break_layout(mobile_chat):
    """TC-25: A very long word wraps inside the bubble instead of making the page scroll sideways."""
    mobile_chat.send_with_enter("a" * 300)
    mobile_chat.wait.until(EC.visibility_of_element_located(mobile_chat.USER_MESSAGES))
    assert not mobile_chat.has_horizontal_scroll()
