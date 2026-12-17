<div align="center">

# 🧪 Haven Chat QA

**Manual and automated testing of my Haven Chat app: test plan, 30 test cases, a Selenium suite and bug reports.**

[![CI](https://github.com/yan-12ai/haven-chat-qa/actions/workflows/ui-tests.yml/badge.svg)](https://github.com/yan-12ai/haven-chat-qa/actions/workflows/ui-tests.yml)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=flat-square&logo=selenium&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

<img src="bug-reports/evidence/BUG-001-1-before-reload.png" alt="Screenshot from bug report BUG-001" width="700">

</div>

Manual and automated testing of [Haven Chat](https://github.com/yan-12ai/haven-chat), my React chat app for renters ([live demo](https://yan-12ai.github.io/haven-chat/)).

I wanted to practise the full QA process on a real app, so this has a test plan, written test cases, an automated Selenium + pytest suite, bug reports and a test summary report.

In total there are 30 test cases, 25 of them automated, and I found 2 bugs. The serious one is that your message gets lost if you reload the page while Haven is replying.

| What | Where |
|---|---|
| Test plan | [`docs/test-plan.md`](docs/test-plan.md) |
| Test cases (steps, expected and actual result, status) | [`test-cases/haven-chat-test-cases.csv`](test-cases/haven-chat-test-cases.csv) |
| Bug reports with screenshots | [`bug-reports/`](bug-reports/) |
| Test summary report | [`docs/test-summary-report.md`](docs/test-summary-report.md) |
| Automated tests | [`automation/`](automation/) |

## Bugs found

| ID | Title | Severity |
|---|---|---|
| [BUG-001](bug-reports/BUG-001-message-lost-on-reload-during-reply.md) | User's message is lost if the page is reloaded while Haven is replying | Major |
| [BUG-002](bug-reports/BUG-002-delete-without-confirmation.md) | Conversation is deleted straight away, with no confirmation or undo | Minor |

## What's tested

- Smoke tests: the app loads, sending with Enter and with the Send button, suggested prompts
- Input validation: empty and spaces-only messages, the 2,000 character limit (1,999 / 2,000 / 2,001), Shift+Enter, trimming spaces
- Security: HTML typed into a message should show as text and not run
- Reply states: Stop, error and Try again, not being able to send again while a reply is coming
- Conversations: titles, new chat, switching chats, delete, history after a reload
- Mobile: the sidebar drawer on a phone-sized screen and long words wrapping

## How the automation is set up

```
automation/
  conftest.py          browser setup, new Chrome for each test, screenshot if a test fails
  pytest.ini           smoke / regression markers
  pages/chat_page.py   page object with all locators and actions for the chat screen
  tests/
    test_smoke.py
    test_input_validation.py
    test_reply_states.py
    test_conversations.py
    test_responsive.py
```

- I used the Page Object Model, so the tests don't use locators directly. If the UI changes, only `chat_page.py` needs updating.
- Waits use `WebDriverWait` instead of `sleep()`, because replies stream in at different speeds.
- Each test gets a fresh browser. The app saves chats in localStorage, so otherwise one test could affect the next.
- TC-22 checks the BUG-001 behaviour and is marked `xfail` with the bug id. Once the bug is fixed the test will pass and pytest will point it out, so the marker can be removed.
- GitHub Actions runs the smoke tests and then the full suite on every push, and once a day against the live site. It uploads an HTML report.

## How to run

You need Python 3.10+ and Google Chrome.

```bash
cd automation
pip install -r requirements.txt

pytest                    # all tests against the live demo
pytest -m smoke           # just the 4 smoke tests
pytest --html=reports/report.html --self-contained-html   # with an HTML report
HEADED=1 pytest -m smoke  # see the browser while it runs
```

To test a local copy of Haven Chat instead of the live site:

```bash
BASE_URL=http://localhost:5173/ pytest
```

On Windows PowerShell: `$env:BASE_URL="http://localhost:5173/"; pytest`

## Tools

Python, Selenium WebDriver, pytest, pytest-html, GitHub Actions, Chrome DevTools
