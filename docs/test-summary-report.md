# Test Summary Report – Haven Chat

**Build tested:** `8e205fd` · **Browser:** Chrome 158 · **Date:** December 2026 · **Tester:** Ayan Ahmad

## Results

| | Count |
|---|---|
| Test cases written | 30 |
| Automated | 25 (27 test runs, because TC-07 runs 3 boundary values) |
| Manual only | 5 |
| Executed | 25 |
| Passed | 24 |
| Failed | 1 (TC-22 → BUG-001) |
| Not run yet | 5 manual cases (TC-26 to TC-30) |

Automated run: **26 passed, 1 expected failure (BUG-001)** in about 75 seconds.

## Defects found

| ID | Title | Severity | Priority | Status |
|---|---|---|---|---|
| [BUG-001](../bug-reports/BUG-001-message-lost-on-reload-during-reply.md) | User's message is lost if the page is reloaded while Haven is replying | Major | High | Open |
| [BUG-002](../bug-reports/BUG-002-delete-without-confirmation.md) | Conversation is deleted instantly, with no confirmation or undo | Minor | Medium | Open |

## What works well
- Input rules are solid: empty and spaces-only messages are blocked, and the 2,000-character limit is enforced exactly at the boundary.
- HTML typed by the user is shown as text, so the script test (TC-11) could not run code.
- Stop, error and Try again all behave correctly.
- Mobile layout holds up, including very long words.

## Risks and recommendations
1. **Fix BUG-001 before release.** Users who refresh or close the tab during a reply lose their question without any warning.
2. Add undo or a confirmation for delete (BUG-002), especially on mobile where the bin icon is always visible.
3. Run the 5 manual cases, especially keyboard-only use and Firefox/Edge, before calling the release ready.
4. Only the mock API was tested. The real server connection needs its own testing once a backend exists.

## Exit criteria check
- Smoke tests: all passed ✅
- High-priority cases executed: all ✅
- No open Critical defects ✅ (1 open Major defect, reported with steps and evidence)
