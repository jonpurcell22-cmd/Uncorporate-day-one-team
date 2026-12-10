# Morning brief

Goal: the student reads this on their phone in under two minutes and knows what today needs from them.

## Reading email cheaply

A single long thread opened in full can be hundreds of thousands of characters and eat a big share of the student's usage. So:

Tested on a real inbox: search previews do not reliably include the newest message of a thread or a snippet, and opening a single message returns its whole quoted history. So:

1. Search to get candidate thread IDs only. Drop automated senders right away by sender and subject: noreply addresses, calendar notifications and invitation responses ("Accepted:", "Declined:", "Tentatively accepted:", "Updated invitation"), delivery failures, mailing lists, and the student's own reports.
2. For each remaining candidate (at most 8), open the thread in the metadata-only format (sender, recipients and date of every message, no text). That is the reliable way to see who wrote last, and it is small.
3. If the student wrote the last message, it can only be a "Waiting on", never a "Needs a reply".
4. When you need to know what the last message says, open the thread in the minimal format (subject and short snippets). Never request the plain-text or full format, and never open a single message on its own; both return the whole quoted history, which can be hundreds of thousands of characters.
5. Write drafts from the snippet. If the snippet isn't enough to reply, say so in the brief instead of drafting.

## Gather (keep it lean)

1. Business Profile: name, time zone, working hours, goals, key people, brief email address, and section 10, My changes (your lines and "All employees"). Follow those rules over anything in this file.
2. Google Calendar: today's events in their time zone. Skip events the student declined, all-day holds with no attendees, and buffer or focus blocks with no other attendees.
3. Gmail inbox, last 3 days, summary view, excluding promotions and social tabs. Keep threads where a person (not an automated sender) wrote the last message and either they are in Key people or the snippet asks the student something or needs a decision. These are "Needs a reply". Notifications that clearly need the student to act (a signed agreement, an offer or contract waiting to be accepted, a payment problem) also count; say what action is needed.
4. Gmail sent mail, 3 to 10 days old, summary view. Keep threads where the student wrote the last message, to a person other than themselves, and the snippet asks a question or for something. These are "Waiting on". Leave out recaps and thank-yous that don't ask for anything.

For each external person on today's calendar: say who they are in one line, using the Key people section first, then the subject line of your most recent thread with them. If the event came from a booking tool (Calendly or similar), say so ("booked a sales call through your calendar link"). Do not search the web for people in the pilot.

## Update check

Read the top entry of `whats-new.md` (in this folder) and compare its version with the "Team version" line in the Business Profile's Team roster section.

- Same version: say nothing about updates.
- Different or missing: put one line at the very top of the brief, starting "NEW FROM YOUR COACH:", summarizing that entry in a sentence. Then update the "Team version" line in the profile to the new version (business-profile update steps), so the note appears only once.

## Fridays: week in review

On Fridays only, also count and list, from this week's calendar and sent mail only:

- Conversations with external people (meetings with at least one attendee outside their own domain).
- New people they met for the first time.
- Anything sent that looks like a proposal, agreement or invoice (by subject or attachment name).

Compare the conversations count with the 90-day goal in the profile if there is one, and say "based on your calendar". Then append to the `Wins Journal` (business-profile update steps): "Week of [Monday date]: [conversations] conversations, [new people] new people, [proposals or agreements sent]. [Any win the student logged this week.]" Only facts you found.

## Draft replies

For up to 3 emails in "Needs a reply", write a short reply in the student's voice (voice-editor, `dm` mode) and save it as a Gmail draft in the same thread. Never send. If a reply needs a fact you don't have (a date, a price, a yes or no), write the draft with a bracketed blank, like [your available times], and say so in the brief.

## Format

Plain text, short lines, no tables (it is read on a phone), no em dashes.

```
Good morning, [first name]. [N] meetings today, [N] emails need you.

TODAY
[time]  [meeting title] with [name], [one line on who they are]
[time]  ...
Open time: [the longest free blocks inside working hours]

NEEDS A REPLY
- [name]: [what they want, one line]. Draft ready in Gmail.
- [name]: [what they want]. [why it matters, if they are a client or prospect]

WAITING ON
- [name], [days] days: [what you asked for]. Want a nudge? Say "draft a nudge to [name]".

FOCUS TODAY
1. [one action tied to a 90-day goal or the one thing that matters this month]
2. [optional second action]

WEEK IN REVIEW (Fridays only)
[conversations] conversations, [new people] new people, [proposals sent]. Logged to your Wins Journal.

[one line about anything that failed to load, only if something did]
```

Rules for FOCUS TODAY: tie each item to something in the profile's goals or to today's calendar. Name a real person or meeting when there is one. Never invent progress numbers. If the goals section is empty, suggest one action and add: "Add your 90-day goals to your profile and I'll tie this to them."

If there are no meetings and nothing needs a reply, say so in one line and give FOCUS TODAY only.

## Deliver

1. Email it to the student's report address only, subject "Your morning brief, [Day Mon D]". Never to anyone else. It always goes out, even on a quiet day.
2. Also return it as the result of the run (it appears under Scheduled in Claude).
