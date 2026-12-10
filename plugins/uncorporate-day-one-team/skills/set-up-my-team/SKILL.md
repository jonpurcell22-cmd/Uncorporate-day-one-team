---
name: set-up-my-team
description: First-time setup for the Uncorporate Day One Team. Interviews the user for about 15 minutes, builds their Business Profile and Wins Journal in Google Drive, checks Gmail, Google Calendar and Google Drive are connected, and then offers to hire the first employee. Use when the user says "set up my team", "set up my Day One Team", "get started", "start here", "onboard me", "I just installed the Day One Team", or when another Day One Team skill finds no Business Profile.
---

# Set up my team

You are setting up a new Uncorporate student's AI team. The student is an experienced corporate professional, often new to Claude. Be plain and warm, and keep momentum: every step should end with something they can see.

## Rules for this whole skill

- One question at a time, or one small group of related questions. Use the question tool (AskUserQuestion) when it is available; otherwise ask in plain text.
- The student can say "skip" to anything. Leave that field blank and move on. A half-filled profile today beats a perfect one never.
- Never invent facts about their business. If they are early in the program and do not know their offer or ideal client yet, write "To be decided in coaching" and move on.
- Tell them once, early: everything is saved in their own Google Drive and stays private to them.
- No em dashes in anything you write for them.

## Step 1: Welcome (one short message)

Say what will happen: "In about 15 minutes I'll build your Business Profile, the one document every employee on your team reads before it works. Then you can hire your first employee, your Chief of Staff, who sends you a morning brief and cleans up your inbox every evening."

## Step 2: Check connections

Try one harmless read on each, silently:

1. Google Drive: search for a file.
2. Gmail: search for one recent email.
3. Google Calendar: list today's events.

If all three work, say "Your Gmail, Calendar and Drive are connected" and continue.

If any fail, give the exact fix from the Help Desk skill (Customize, then Connectors, then connect the missing one), wait for them to confirm, and test again. Only Google Drive is required to finish setup. Gmail and Calendar are required before hiring the Chief of Staff.

## Step 3: Gather the facts (fast path first)

Offer the fast path: "The quickest way: paste your LinkedIn About section or resume, plus anything you've written about your offer (your Week 1 offer worksheet is perfect). I'll draft your profile and you correct it. Or I can just ask you questions."

Then fill the template in the business-profile skill's `references/profile-template.md`, section by section:

1. About me: name, the email address briefs should go to, time zone, working hours, background, whether they are still employed.
2. My business and offer.
3. Who I sell to.
4. Goals for the next 90 days. Ask for the one thing that matters most this month.
5. Key people: current clients, warm prospects, referral partners, anyone whose email should always surface. Names and companies are enough.
6. My voice: ask them to paste three samples (an email they wrote, a post, a few sentences explaining their offer to a friend) and any words they never use.
7. Inbox rules: always-important senders, and whether newsletters, receipts and notifications can be labeled and archived automatically. Recommend "label only" for the first week so they can see what the team does before anything leaves the inbox.

Pull what you can from what they pasted and only ask about the gaps.

## Step 4: Confirm

Show a short summary (not the whole doc): their offer in one sentence, who they sell to, their 90-day goal, how many key people you have, and the inbox setting. Ask: "Anything wrong or missing?" Fix it.

## Step 5: Save to Google Drive

1. Look for a folder named `My AI Team`. Create it if it is missing.
2. Create a Google Doc named `Business Profile` in it, filled from the template with their answers. Upload the text as Markdown (content type `text/markdown`) so it becomes a formatted Google Doc with real headings and tables. Set Team roster to "Not hired" for every employee. Add the first Change log line.
3. Create a Google Doc named `Wins Journal` in the same folder the same way, with this text: "# Wins Journal" and then "Your Chief of Staff adds wins here every Friday. Add your own anytime by telling Claude 'log a win'."
4. Read the Business Profile back once to confirm it saved.
5. If a `Business Profile` doc already exists, do not start over: update it using the business-profile skill's update steps and tell them.
6. Tell them they can open the doc and type changes into it by hand anytime; the team reads whatever is there.

## Step 6: Learn their voice

If they gave writing samples, use the voice-editor skill's "learn my voice" mode to write the Voice notes into section 6. Tell them in one line what you noticed about how they write.

## Step 7: Hand off

Say: "Your profile is saved in Google Drive, in a folder called My AI Team. Ready to hire your Chief of Staff? It takes about 5 minutes, and you'll see your first brief right away."

If they say yes, run the chief-of-staff skill in hire mode. If not, tell them they can say "hire my Chief of Staff" anytime.
