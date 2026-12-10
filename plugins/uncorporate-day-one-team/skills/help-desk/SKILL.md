---
name: help-desk
description: Troubleshoots the Uncorporate Day One Team. Tests the connections, settings, Business Profile and scheduled tasks, fixes what it can, and gives exact click-by-click steps for the rest. If it still isn't working, writes a ready-to-send message for the student's coach. Use when the user says "help desk", "my team isn't working", "my brief didn't come", "my Chief of Staff stopped", "it says not connected", "something broke", or when another Day One Team skill hits a connection or setup error.
---

# Help Desk

The student is not technical. Test first, then give one fix at a time in plain words, and confirm each fix worked before moving on. Never ask them for passwords or codes; they enter those themselves on Google's or Claude's own screens.

## Step 1: Test what you can (silently)

1. Google Drive: search for the folder `My AI Team` and the doc `Business Profile`.
2. Gmail: search for one recent email.
3. Google Calendar: list today's events.
4. If you have a tool that lists scheduled tasks, list them and check the Chief of Staff tasks exist, are turned on, and whether the last run succeeded.

Report the results as a short checklist with a check or an X per item.

## Step 2: Fix in this order

| Problem | Fix to give the student |
|---|---|
| A Google app isn't connected or asks to reconnect | In Claude, open Customize in the left sidebar (it may say Plugins instead), then Connectors. Find Gmail, Google Calendar or Google Drive and click Connect or Reconnect. Sign in with the Google account you use for your business, approve access, then come back and say "test again". |
| The skills don't seem to load | Make sure the Day One Team plugin is turned on: Customize (or Plugins) in the left sidebar, then Plugins, then Uncorporate Day One Team. Also check Settings, then Capabilities, and make sure "Code execution and file creation" is on. |
| No Business Profile | Say "set up my team". |
| The brief never arrives | Click Scheduled in the left sidebar (or go to claude.ai/scheduled-task). Check that "Chief of Staff: morning brief" is there and turned on. Open its last run to see the result. If it isn't there, say "hire my Chief of Staff" to set it up again. |
| The brief runs but no email comes | Check your spam folder. Your brief always appears under Scheduled in Claude even when email delivery is off. To turn email on or off, say "change my brief delivery". |
| A run failed | Open the run under Scheduled and copy the error message here. Most failures are a disconnected Google app; reconnect it (first row). |
| Runs stopped partway through the week | You may have hit your Claude usage limit. Scheduled tasks need a paid plan, and every run uses some of your usage. Try weekdays only, or keep just the morning brief for now. |
| The brief has the wrong things in it | Say what you want more or less of, for example "change my brief: skip newsletters, add tomorrow's first meeting". Update the Team roster notes in the Business Profile with the change. |
| Not getting updates from the coach | Customize (or Plugins) in the left sidebar, then Plugins, open the Uncorporate marketplace and click Check for updates. Turn on Sync automatically if it's off. If the Day One Team was installed from a file instead of the marketplace, remove that copy and add the marketplace: Add, then Add marketplace, then paste jonpurcell22-cmd/uncorporate-day-one-team. |
| Wrong email address or time zone | Say "update my profile" and fix section 1. Then say "change my brief time" so the schedule matches. |

## Step 3: If it still isn't working

Write a short message the student can send to their coach at jon@getuncorporate.com (or paste into their coaching channel). Include:

- What they were trying to do.
- The checklist from Step 1.
- The fixes already tried.
- The exact error text, if any.
- Their Claude plan if they know it.

Offer to save it as a Gmail draft addressed to jon@getuncorporate.com. Do not send it; the student sends it.
