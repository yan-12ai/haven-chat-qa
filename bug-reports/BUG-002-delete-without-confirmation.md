# BUG-002: Conversation is deleted instantly, with no confirmation or undo

| Field | Value |
|---|---|
| **Severity** | Minor (usability) |
| **Priority** | Medium |
| **Status** | Open |
| **Module** | Sidebar – delete conversation |
| **Environment** | Chrome 158 (Linux), Haven Chat build `8e205fd` |
| **Found by** | Exploratory testing |

## Steps to reproduce
1. Send any message, e.g. `Show me 2 BHK flats to rent under ₹30,000`, and wait for the reply.
2. In the sidebar, hover over the conversation and click the bin icon.

## Expected result
The app asks the user to confirm (or shows an "Undo" option for a few seconds), because deleting cannot be reversed.

## Actual result
The conversation is deleted straight away with no confirmation and no undo. On mobile, the bin icon is always visible next to each chat, so it is easy to tap by mistake while trying to open a conversation.

## Evidence
| Before clicking the bin icon | Straight after |
|---|---|
| ![before](evidence/BUG-002-1-before-delete.png) | ![after](evidence/BUG-002-2-after-delete.png) |

## Suggestion
Show a small "Conversation deleted · Undo" message for about 5 seconds, or a confirm dialog.

## Reproducibility
Always.
