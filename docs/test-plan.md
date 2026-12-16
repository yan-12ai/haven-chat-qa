# Test Plan – Haven Chat

| | |
|---|---|
| **Application** | Haven Chat – chat assistant for renters ([live demo](https://yan-12ai.github.io/haven-chat/), [source](https://github.com/yan-12ai/haven-chat)) |
| **Version tested** | `8e205fd` (main branch) |
| **Prepared by** | Ayan Ahmad |
| **Date** | December 2026 |

## 1. Objective
Check that a user can ask Haven questions and get replies, that the input rules work, that chat history is saved correctly, and that the app works on desktop and mobile screen sizes. Find and report any defects before the next release.

## 2. Scope

**In scope**
- Sending messages (Enter key, Send button, suggested prompts)
- Input validation: empty input, spaces only, 2,000-character limit, Shift+Enter
- Reply states: streaming, Stop, error and Try again
- Conversations in the sidebar: title, new chat, switching, deleting
- Saving history in the browser (localStorage) across page reloads
- Mobile layout (390 × 844) and the conversations drawer
- Basic security check: HTML typed by the user must not run

**Out of scope**
- The real backend API. The app uses a built-in mock API, so reply content is not tested for accuracy.
- Performance and load testing
- Full accessibility audit (only basic keyboard checks are included)

## 3. Test approach

| Type | What it means here | How |
|---|---|---|
| Smoke | 4 quick checks that the app loads and the main chat flow works | Automated (`-m smoke`) |
| Functional | Each feature checked against expected behaviour | Manual + automated |
| Boundary value analysis | Message length at 1,999 / 2,000 / 2,001 characters; counter at 1,600 / 1,601 | Automated |
| Negative testing | Empty input, spaces only, sending while a reply is streaming, forced error | Automated |
| Regression | Full automated suite, run before each release and in CI | Automated (`-m regression`) |
| Exploratory | Unscripted testing of reloads, deleting, odd input | Manual |
| Responsive | Phone screen size | Automated |

**Automation:** Python, Selenium WebDriver and pytest, using the Page Object Model (`automation/pages/chat_page.py`). Each test opens a fresh browser so saved history from one test cannot affect another. A screenshot is saved when a test fails.

## 4. Test environment
- Ubuntu Linux, Google Chrome 158 (headless), ChromeDriver 158
- Python 3.13, Selenium 4.55, pytest 9.1
- Production build of Haven Chat served locally (`vite preview`), and the live GitHub Pages site

## 5. Entry and exit criteria
**Entry:** build passes the app's own unit tests; the app opens in the browser.

**Exit:**
- All smoke tests pass
- All high-priority test cases executed
- No open Critical defects; Major defects reported with clear steps to reproduce

## 6. Defect severity used

| Severity | Meaning |
|---|---|
| Critical | App unusable, or data/security risk with no workaround |
| Major | A main feature fails or user data is lost, a workaround exists |
| Minor | Feature works but behaves unexpectedly or is inconvenient |
| Trivial | Cosmetic issue |

## 7. Deliverables
- Test cases: `test-cases/haven-chat-test-cases.csv`
- Automated tests: `automation/`
- Bug reports: `bug-reports/`
- Test summary report: `docs/test-summary-report.md`
