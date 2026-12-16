# BUG-001: User's message is lost if the page is reloaded while Haven is replying

| Field | Value |
|---|---|
| **Severity** | Major (user data is lost) |
| **Priority** | High |
| **Status** | Open |
| **Module** | Chat history / saving to the browser |
| **Environment** | Chrome 158 (Linux), Haven Chat build `8e205fd` |
| **Found by** | Exploratory testing; now covered by automated test TC-22 (marked as expected to fail) |

## Steps to reproduce
1. Open Haven Chat with no saved history.
2. Send: `Can I book a viewing?` and wait for the reply to finish.
3. Send: `What documents do I need for the rent agreement?`
4. While the reply is still loading (typing dots or words appearing), reload the page (F5).

## Expected result
After the reload, both questions are still in the conversation. The unfinished reply can be shown as "Reply stopped".

## Actual result
The second question disappears completely. Only the first question and its reply are left. The user has to type the question again and may not notice it was lost.

**Also happens in a new chat:** if the very first message of a new chat is reloaded mid-reply, the whole conversation disappears from the sidebar.

## Evidence
| Before reload (reply loading) | After reload |
|---|---|
| ![before](evidence/BUG-001-1-before-reload.png) | ![after](evidence/BUG-001-2-after-reload.png) |

## Possible cause (for the developer)
In `src/state/ChatContext.tsx`, chat history is saved to localStorage only when no reply is streaming:

```ts
if (persist && streaming === null) saveState(state)
```

The user's message is added at the same moment the reply starts, so it is not saved until the reply finishes. The app already turns unfinished replies into "stopped" when it loads, so saving once when the user's message is added would be enough.

## Reproducibility
5/5 attempts.
