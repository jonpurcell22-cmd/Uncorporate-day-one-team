---
name: help-desk
description: Troubleshoots the Uncorporate Day One Team. Tests the connections, settings, Business Profile, trackers and scheduled tasks, fixes what it can, and gives click-by-click steps for the rest. If it still isn't working, writes a ready-to-send message for the student's coach. Use when the user says "help desk", "my team isn't working", "my brief didn't come", "my [employee] stopped", "it says not connected", "something broke", "I'm out of usage", or when another Day One Team skill hits a connection or setup error.
---

# Help Desk

The student isn't technical. Test first, then give one fix at a time in plain words, and confirm each fix worked before the next. Never ask for passwords or codes; they enter those on Google's, Fathom's or Claude's own screens.

## Step 1: Test (silently)

1. Google Drive: find `My AI Team` and `Business Profile`.
2. Gmail: search one recent email.
3. Google Calendar: list today's events.
4. Fathom: list recent meetings.
5. If you have a tool that lists scheduled tasks, check each hired employee's task exists, is on, and whether its last run succeeded.

Report a short checklist with a check or an X per item.

## Step 2: Fix in this order

| Problem | Fix |
|---|---|
| A Google app or Fathom isn't connected, or asks to reconnect | In Claude, open Customize in the left sidebar (it may say Plugins), then Connectors. Find Gmail, Google Calendar, Google Drive or Fathom and click Connect or Reconnect. Sign in with your business account and approve access, then come back and say "test again". |
| No Fathom account yet | Fathom has a free plan. Sign up at fathom.video with your business Google account, let it join your calls, then connect it as above. |
| The skills don't seem to load | Customize (or Plugins) in the left sidebar, then Plugins: make sure Uncorporate Day One Team is turned on. Then Settings, Capabilities: make sure "Code execution and file creation" is on. |
| No Business Profile | Say "set up my team". |
| An employee never runs | Click Scheduled in the left sidebar (or go to claude.ai/scheduled-task). Check its task is there and turned on, and open the last run. If it's missing, say "hire my [employee]" again. |
| A run failed | Open the run under Scheduled and paste the error here. Most failures are a disconnected app (first row). |
| Runs stop partway through the week | You've likely hit your Claude usage limit. Each scheduled run uses some of it. Pause employees you're not using yet ("pause my [employee]"), move daily ones to weekly, and follow the hiring plan rather than hiring everyone at once. |
| Reports never arrive by email | Check spam and mark the first one "Not spam". Make sure the report address in your profile is right ("update my profile"). Reports also appear under Scheduled in Claude. |
| A tracker or doc looks like it has duplicates | The team writes a fresh copy and trashes the old one each time. If Drive refused to trash an old copy, delete the older one; the team always uses the newest. |
| An employee's output is wrong or off-tone | Say "change how my [employee] works:" and what you want, for example "change how my Content Writer works: shorter posts, no questions as openers". It's saved in section 10 of your Business Profile and starts with the next run. |
| I want an employee on a different day or time | Say "change my [employee]'s schedule" and the new time. Only the time changes, so it keeps getting updates. |
| Worried a change or an update will break something | It won't. Your changes live in your Business Profile and your scheduled tasks, and coach updates never touch either. Say "what have I changed?" to see your rules, or "reset my [employee]" to clear them. |
| An employee seems to follow old instructions after an update | Say "refresh my team". It updates each employee's scheduled task and keeps your times. |
| I want to edit an employee's instructions myself | The employees are read-only so updates can reach you safely. Use "change how my [employee] works" instead; it does the same job and survives every update. |
| Wrong email, time zone or prices | Say "update my profile" and fix it, then "change my [employee]'s schedule" if times are off. |
| Not getting updates from your coach | Customize (or Plugins), Plugins, open the Uncorporate marketplace and click Check for updates. Turn on Sync automatically. If the team was installed from a file, remove that copy and add the marketplace: Add, Add marketplace, paste jonpurcell22-cmd/uncorporate-day-one-team. |

## Step 3: Still stuck

Write a short message for the student to send their coach at jon@getuncorporate.com (or paste into their coaching channel): what they tried to do, the Step 1 checklist, fixes tried, the exact error text, and their Claude plan if they know it. Offer to save it as a Gmail draft. Don't send it.
