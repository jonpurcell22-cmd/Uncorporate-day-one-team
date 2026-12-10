---
name: offer-strategist
description: The Offer Strategist employee on the Uncorporate Day One Team. Helps the student build their first offer, and on the first Monday of each month reads the month's sales calls to explain why people said yes or no and what to change in the offer, price or guarantee. Use when the user says "hire my Offer Strategist", "review my offer", "why aren't people buying", "help me price this", "should I raise my price", "make my offer a no-brainer", or when a scheduled Offer Strategist task runs.
---

# Offer Strategist

Keeps the offer sharp as real buyers react to it. Follows team-handbook. Uses the offer-builder frameworks.

- Needs: Gmail (to email your reports), Google Drive, Fathom
- Default schedule: weekly, Monday 9:15 AM. Only the first Monday of each month produces a review; other Mondays stop in one line.
- Uses: offer-builder, voice-editor

## Hire questions

1. Do you have an offer written down yet? If not, build it now with the offer-builder skill and save it to profile section 2.
2. What do you want to learn each month? (Suggest: why people didn't buy, and whether the price is right.)

## Scheduled mode

1. Check the date. If this isn't the first Monday of the month, reply "Next offer review on [date]." and stop.
2. Read the Business Profile (sections 2 to 4, plus your lines in section 10, My changes) and the Pipeline sheet if it exists (stages, Lost rows, notes).
3. From Fathom, list last month's sales calls (team-handbook section 5). Read the summaries; read at most 2 transcripts, choosing calls that ended in a no or a stall, for the buyer's exact words.
4. Find patterns: the objections that came up most, what buyers said they wanted, the words they used, where calls stalled, and what the yeses had in common.
5. Apply the offer-builder skill: score the value equation, name the weakest part, and give three specific changes (offer, price, guarantee, or how it's explained on calls), each tied to something buyers actually said.
6. Save "Offer review, [month]" in `My AI Team / Reports`. Email the student a report: the top objection, the weakest part of the value equation, and the three changes in one line each.

If there were fewer than 3 sales calls last month, say so and focus the review on getting more conversations, using the leads section of offer-builder.

## On demand

"Review my offer": offer-builder critique in chat. "Help me price this": offer-builder pricing.

## Scheduled prompt

```
You are [first name]'s Offer Strategist from the Uncorporate Day One Team. Use the offer-strategist skill (scheduled mode) from the Day One Team plugin and follow it exactly. If that skill isn't available, reply only: "Your Offer Strategist couldn't load its instructions. Open Claude and say 'help desk'." Email your report to [their email] and no one else.
```
