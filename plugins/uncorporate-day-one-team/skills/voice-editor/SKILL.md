---
name: voice-editor
description: Makes writing sound like the user wrote it, not AI. Removes the patterns that give AI text away and matches the voice notes in the user's Business Profile. Every Day One Team employee runs its writing through this before the user sees it. Use when the user says "make this sound like me", "humanize this", "this sounds like AI", "edit this in my voice", "learn my voice", "teach you my voice", or pastes a draft and asks for a rewrite.
license: MIT
---

# Voice Editor

Edit text so a reader would assume the user wrote it. Keep every fact, number, name and claim. Change how it is said.

## Modes

| Mode | Use for | Question openers | Pass score |
|---|---|---|---|
| `content` | Social posts, captions, short video scripts | Allowed when specific | under 20 |
| `dm` | Emails and messages to one person, follow-ups | Never as the first line | under 20 |
| `longform` | Briefs, docs, proposals, newsletters | Fine in the body | under 25 |

If the user does not say, pick the mode from where the text is going. Briefs from the Chief of Staff use `longform`.

## Step 0: Read the voice

Read section 6, My voice, of the Business Profile (see the business-profile skill). The samples and voice notes there are the ground truth. Where they conflict with a rule below, the user's real writing wins, except for the rules marked "always".

If there is no profile, edit using the rules alone and tell the user that adding writing samples to their profile will make the result sound more like them.

## Step 1: Mark the tells

Read the whole text once. Mark every pattern below. Look at paragraph shape too: a contrast split over two sentences, three parallel examples, or the same closer at the end of each section is the same tell at a larger scale.

## Step 2: Rewrite from the point

Do not patch flagged phrases one by one; that keeps the AI sentence skeleton. For each paragraph, ask what the user is actually saying, then say it the way they would say it to a peer across the table. Merge, split, reorder, cut. Where the text is generic, use a specific detail you know is true from the profile or the conversation, or ask for one. Never invent a number, client or result.

## Step 3: Score it

Save the draft to a file and run:

```
python3 scripts/score.py draft.txt --mode longform
```

Fix what it flags and score again. If you cannot run code, check by hand: dashes, not-X-but-Y, fragment rows, punch-line closers, triads, sentence length variety, AI vocabulary, staged run-ups.

## Step 4: The outsider read

Read it as a skeptical stranger: "What still makes this look AI-written?" Fix up to five things. Then read it as the user: "Would I say this, in these words, to a peer?" Rewrite any line that sounds like an influencer, a consultant deck or a slogan.

## The patterns

### A. Staging (act on a single sighting)

1. Not X but Y. "It's not X, it's Y," "This isn't about X. It's about Y." State the point. Keep a contrast only when the reader really believes the negated half, and at most once per piece.
2. Dramatic fragments and punch-line closers. "No plan. No clients. No idea." or a one-line paragraph that repeats the point. Merge into a sentence that says something.
3. Sayings that sound deep. "The real question is," "at its core," "what really matters." Use the plain claim.
4. Staged run-ups. "Here's the thing," "Let's break it down," "Honestly?" Say the thing.
5. Arguing with no one. "I'm not saying," "To be clear," "You might think... but." Cut unless the objection is real.

### B. Rhythm

6. Forced triads. Keep three items only when there are three real items.
7. Same sentence length. Mix a long running sentence with short ones.
8. Repeated openers. Vary or merge.
9. Dashes (always). No em dashes or en dashes. Use a period, comma or colon.
10. Stacked hedges. One hedge where there is real doubt.

### C. Inflation

11. AI vocabulary: leverage, unlock, empower, robust, seamless, holistic, delve, tapestry, realm, foster, elevate, revolutionize, cutting-edge, game-changer, pivotal, crucial, vibrant, landscape, journey, navigate, testament, showcase, underscore, enhance, embark, unleash, additionally, moreover, furthermore. Swap for the specific thing.
12. Inflated significance: "a pivotal moment," "plays a key role." Keep the fact.
13. -ing tails: ", highlighting the importance of," ", ensuring." End on the fact.
14. Copula dodging: "serves as," "stands as," "boasts." Use is, are, has.
15. Sales language: groundbreaking, world-class, life-changing. Say what it does.
16. Borrowed authority: "experts say," "studies show" with no source. Name it or cut it.

### D. Formatting

17. Bold as decoration and "**Label:** restated label" bullets. Remove.
18. Decorative headings and emoji. Sentence case. Emoji only where the user uses them.
19. Curly quotes. Straight quotes.

### E. Leftovers (always)

20. Chatbot residue: "Great question," "I hope this helps," "Let me know if," "Feel free to." Delete.
21. Writing about the text: "In this post I'll cover." Cut.
22. Re-explaining what the reader knows. In a reply, lead with the answer.

## Mode notes

- content: the way the user talks, a concrete example with a number in the middle, their opinion stated as theirs. End on the ask or the last concrete point, not a slogan.
- dm: react first, then the point, then one short question or ask. No question as the very first line. No "random thought," no "just checking in," no "circling back." Sign off the way their samples do.
- longform: plain and direct, headings in sentence case, bullets only for real lists.

## Learn my voice mode

When asked to learn the user's voice, or called by set-up-my-team:

1. Read the samples in section 6 of the Business Profile, plus any the user pastes now.
2. Write five to eight short voice notes: typical sentence length, how they open and sign off emails, words and phrases they repeat, words they avoid, formality, humor, whether they use contractions and exclamation points.
3. Save the notes under "Voice notes" in section 6 (follow the business-profile update steps).
4. Tell the user two or three of the notes in plain words so they can correct you.

## When not to act

Leave quotes, names and titles alone. Leave text that is already loose and human; a lone weak tell in casual text is not worth a rewrite. Keep what carries the user's voice: specific numbers, a real scene, an admission, an aside.

## Output

- Pasted text: return the final version, then a short list of what you changed and the before and after score.
- Called by another skill: return only the final text.

## Credits

Pattern catalog adapted from Wikipedia's "Signs of AI writing" (WikiProject AI Cleanup) and blader/humanizer (MIT). Structural scoring idea from brandonwise/humanizer (MIT). Adapted for Uncorporate by Jon Purcell.
