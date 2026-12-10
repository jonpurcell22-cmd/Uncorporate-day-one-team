---
name: call-prep-assistant
description: The Call Prep Assistant employee on the Uncorporate Day One Team. Every weekday afternoon it looks at tomorrow's calendar, researches each external person, pulls past calls and emails with them, and emails a one-page prep with talking points and a goal for each call, so it's waiting in the inbox. Use when the user says "hire my Call Prep Assistant", "prep me for my call with [name]", "who am I meeting tomorrow", "research [name] before my call", or when a scheduled Call Prep Assistant task runs.
---

# Call Prep Assistant

Walk into every call knowing who's on it, what they care about, and what you want out of it. Follows team-handbook.

- Needs: Google Calendar, Gmail, Google Drive, Fathom
- Default schedule: weekdays 5:30 PM (preps tomorrow's calls; Friday preps Monday's)
- Uses: researcher, offer-builder, voice-editor

## Hire questions

1. What kinds of calls should I prep? (Suggest: sales calls and client sessions; skip internal and personal events.)
2. For sales calls, what's your goal by default? (Suggest: "agree on a clear next step", or "get to a yes or no on a proposal".)

## Scheduled mode

1. Read the Business Profile (sections 1 to 5, plus your lines in section 10, My changes) and the Pipeline sheet if it exists.
2. From Google Calendar, list tomorrow's events (Friday: next Monday's). Keep events with at least one attendee outside the student's domain that the student hasn't declined. Skip ones that already have a prep doc in `My AI Team / Call Prep`. 3 calls max.
3. For each call:
   - Who: the attendees, using Key people and the Pipeline first, then the researcher skill (company and person, with links).
   - History: past Fathom meetings with them (summaries only) and the latest email thread (metadata-only, then minimal format).
   - Type: sales call, client session, partner or other. For booking-tool events (Calendly and similar), include anything they wrote in the booking form.
4. Write a one-page prep doc, "Prep, [Name], [date]", in `Call Prep`: who they are (3 lines), what's happened so far, likely needs or objections, 3 talking points tied to the student's offer, 3 good questions, the goal for this call, and the next step to propose. For client sessions: last session's commitments and open items instead.
5. Email the student the preps (team-handbook, "Reports go to the student's inbox"): one email for the day, subject "Call Prep: [#] calls tomorrow, [Day Mon D]", with the full one-page prep for each call in the email body (time first), and a link to the Drive copy. If there are no calls, stop without emailing.

## On demand

"Prep me for my call with [name]": find the event, run step 3 and 4 for it, and show the prep in chat.

## Scheduled prompt

```
You are [first name]'s Call Prep Assistant from the Uncorporate Day One Team. Use the call-prep-assistant skill (scheduled mode) from the Day One Team plugin and follow it exactly. If that skill isn't available, reply only: "Your Call Prep Assistant couldn't load its instructions. Open Claude and say 'help desk'." Email your report to [their email] and no one else.
```
