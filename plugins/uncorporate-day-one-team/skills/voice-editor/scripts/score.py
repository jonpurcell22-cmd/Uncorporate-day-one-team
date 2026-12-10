#!/usr/bin/env python3
"""Score text for AI-writing tells. Higher score = more AI-like (0 to 100).

Usage:
  python3 score.py draft.txt              # report
  python3 score.py draft.txt --json       # machine-readable
  cat draft.txt | python3 score.py -      # from stdin
  python3 score.py draft.txt --mode dm    # dm | content | longform (default longform)

Gate: content and dm should score under 20; longform under 25.
Pure standard library. No network.
Adapted for the Uncorporate Day One Team. Catches word forms of AI vocabulary, dash-split contrasts,
and one-line slogan closers.
"""
import json
import re
import statistics
import sys

AI_WORDS = [
    "leverage", "unlock", "empower", "synergy", "game-changer", "game changer", "robust",
    "seamless", "seamlessly", "holistic", "delve", "tapestry", "realm", "foster", "elevate",
    "revolutionize", "cutting-edge", "world-class", "best-in-class", "mission-critical",
    "paradigm", "meticulous", "intricate", "underscore", "underscores", "pivotal", "boasts",
    "harness", "bolster", "testament", "showcase", "showcasing", "highlighting", "crucial",
    "vibrant", "landscape", "journey", "navigate", "navigating", "transformative",
    "groundbreaking", "enhance", "garner", "interplay", "enduring", "valuable", "quietly",
    "additionally", "moreover", "furthermore", "embark", "unleash", "supercharge",
]
def _word_form(w):
    # Match the word plus plain inflections: leverage, leverages, leveraged, leveraging.
    # No -er/-ers, so "landscaper" does not count as "landscape".
    stem = w[:-1] if w.endswith("e") else w
    forms = re.escape(w) + r"(?:s|es|d|ed)?"
    if stem != w or not w.endswith(("ly", "ing")):
        forms += "|" + re.escape(stem) + r"(?:ing|ed|es)"
    return forms


AI_WORD_RE = re.compile(r"\b(?:" + "|".join(_word_form(w) for w in AI_WORDS) + r")\b", re.I)

STAGING = [
    r"\bhere'?s the thing\b", r"\blet'?s dive in\b", r"\blet'?s break (it|this) down\b",
    r"\bthe real question is\b", r"\bat its core\b", r"\bwhat really matters\b",
    r"\bthe truth is\b", r"\bthe reality is\b", r"\bread that again\b", r"\blet that sink in\b",
    r"\bthat'?s the (real |whole |entire )?(win|point|difference|secret|lesson|game|move|play|trick|unlock)\b", r"\bend of story\b", r"\bmake no mistake\b",
    r"\bhonestly\?", r"\breal talk\b", r"\bthe best part\b", r"\bthe hard part\b",
    r"\bit'?s worth noting\b", r"\bin today'?s\b", r"\bat the end of the day\b",
    r"\bto be clear\b", r"\bthe (problem|catch|kicker|twist|secret)\?", r"\bjust wanted to\b", r"\bcircl(e|ing) back\b", r"\btouch base\b", r"\bdon'?t get me wrong\b", r"\bi'?m not saying\b",
]
CHATBOT = [
    r"\bi hope this helps\b", r"\bgreat question\b", r"\bcertainly!", r"\blet me know if\b",
    r"\bwould you like me to\b", r"\bfeel free to\b", r"\bhappy to help\b",
]
NOT_X_BUT_Y = [
    r"\b(it'?s|that'?s|this is|they'?re|we'?re|you'?re)\s+not\s+(just |only |merely |simply |about )?[^.!?;:—–]{1,60}(?:[,;]|\s*[—–]|\s--)\s*(it'?s|but|they'?re|that'?s|it is)\b",
    r"\bnot\s+(just |only |merely )[\w'-]+(\s[\w'-]+){0,4},?\s+but\b",
    r"\bnot\s+[\w'-]+,?\s+but\b",
    r"\b(isn'?t|aren'?t|wasn'?t)\s+(just |only |about )?[^.!?]{1,60}[.!?]\s+(it'?s|it is|they'?re|it was)\b",
    r"\bnot because\b[^.!?]{1,80}[.!?]?\s*because\b",
    r"\b(that'?s|it'?s|this is|you'?re)\s+not\s+(just\s+)?[^.!?]{1,50}[.!?]\s+(that'?s|it'?s|this is|you'?re)\b",
    r"\b(didn'?t|don'?t|doesn'?t|won'?t)\s[^.!?]{1,50}[.!?]\s+(they|it|you|we|he|she)\s+(did|do|does|will|lost|got|have|had|are|were)\b",
    r"(?:^|[.!?]\s+|\n)not\s+(?:a |an |the |just )?[\w' -]{1,30}\.\s+(?:a |an |the )?[\w' -]{1,30}\.",
]
COPULA = [r"\bserves as\b", r"\bstands as\b", r"\bacts as a\b", r"\bfunctions as\b", r"\brepresents a\b"]
ING_TAIL = re.compile(r",\s+(highlighting|underscoring|emphasizing|ensuring|reflecting|symbolizing|showcasing|contributing to|fostering|cultivating)\b", re.I)
TRICOLON = re.compile(r"\b[\w'-]+(?: [\w'-]+)?, [\w'-]+(?: [\w'-]+)?,? and [\w'-]+\b", re.I)
BOLD_LABEL = re.compile(r"^\s*[-*\d.]+\s*\*\*[^*]{1,40}:\*\*", re.M)
HYPE_PUNCT = re.compile(r"\b\w+\.\s+\w+\.\s+\w+\.(?=\s|$)")  # Every. Single. Day.


def sentences(text):
    flat = re.sub(r"\s+", " ", text.strip())
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'$])", flat)
    return [p for p in parts if len(p.split()) > 0]


def words(s):
    return re.findall(r"[A-Za-z0-9$%'-]+", s)


def count(patterns, text):
    hits = []
    for p in patterns:
        hits += [m.group(0) for m in re.finditer(p, text, re.I)]
    return hits


def analyze(text, mode="longform"):
    findings = []
    sents = sentences(text)
    lens = [len(words(s)) for s in sents] or [0]
    n_words = max(1, sum(lens))
    per1k = 1000.0 / n_words

    def add(name, hits, weight, note):
        if hits:
            findings.append({"pattern": name, "count": len(hits), "weight": weight,
                             "examples": [h.strip()[:80] for h in hits[:3]], "fix": note})

    dashes = re.findall(r"—|–|\s--\s", text)
    add("dash", dashes, 10, "Replace every em/en dash with a period, comma, or colon.")
    add("not-X-but-Y contrast", count(NOT_X_BUT_Y, text), 9,
        "State the point directly. Keep a contrast only if the reader actually believes the negated half.")
    add("staged run-up / deep-sounding saying", count(STAGING, text), 7,
        "Cut the announcement and say the thing.")
    add("chatbot residue", count(CHATBOT, text), 10, "Delete the wrapper.")
    ai = [m.group(0) for m in AI_WORD_RE.finditer(text)]
    add("AI vocabulary", ai, 4, "Swap for the specific thing the word points at.")
    add("copula avoidance", count(COPULA, text), 3, "Use is, are, has.")
    add("-ing tail", [m.group(0) for m in ING_TAIL.finditer(text)], 5, "End the sentence on the fact.")
    add("bold labels", [m.group(0) for m in BOLD_LABEL.finditer(text)], 4, "Drop the bold label or turn the list into prose.")
    add("hype punctuation", [m.group(0) for m in HYPE_PUNCT.finditer(text)], 6, "Write it as one sentence.")

    tri = [m.group(0) for m in TRICOLON.finditer(text)]
    if len(tri) >= 2:
        add("forced triads", tri, 3, "Keep three items only when there really are three.")

    # Fragment rows and one-line closers: 3+ consecutive sentences of <=4 words.
    run, rows = 0, []
    for s, l in zip(sents, lens):
        run = run + 1 if l <= 4 else 0
        if run == 3:
            rows.append(s)
    add("fragment row", rows, 7, "Merge the fragments into one sentence that carries a claim.")

    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    if len(paras) >= 3:
        last = paras[-1]
        is_ask = re.search(r"\b(comment|book|dm|link|reply|click|grab|download|join|tap)\b", last, re.I)
        if len(words(last)) >= 2 and len(words(last)) <= 9 and len(sentences(last)) == 1 and not last.endswith("?") and not is_ask:
            add("punch-line closer", [last], 5,
                "Cut it unless it adds a new fact. End on the last concrete point or the ask.")

    # Standalone closer: last sentence is a short "That's the..." slogan, even in one paragraph.
    if sents:
        tail = sents[-1].strip()
        if (len(words(tail)) <= 7 and not tail.endswith("?")
                and re.match(r"(and |so )?(that'?s|this is|that is|it'?s) (the|how|why|what|it|exactly|where|all)\b", tail, re.I)
                and not any(f["pattern"] == "punch-line closer" for f in findings)):
            add("punch-line closer", [tail], 5,
                "Cut it unless it adds a new fact. End on the last concrete point or the ask.")

    # Repeated openers
    openers = [words(s)[0].lower() for s in sents if words(s)]
    rep = [openers[i] for i in range(2, len(openers))
           if openers[i] == openers[i - 1] == openers[i - 2] and openers[i] not in ("i", "so", "and")]
    add("repeated sentence openers", rep, 3, "Vary or merge the sentences.")

    # Rhythm: low variation in sentence length reads machine-made.
    burst = 0.0
    if len(lens) >= 4:
        mean = statistics.mean(lens)
        burst = statistics.pstdev(lens) / mean if mean else 0
        if burst < 0.35:
            add("flat rhythm", [f"sentence length variation {burst:.2f} (target above 0.45)"], 6,
                "Mix one long running sentence with short ones.")

    if mode == "dm":
        first = sents[0] if sents else ""
        if first.strip().endswith("?"):
            add("question-hook opener (DM)", [first], 8, "Open with the reason you're writing, not a question.")
        if re.search(r"\brandom thought\b", text, re.I):
            add("'random thought' opener (DM)", ["random thought"], 6, "It reads as automated. Just make the point.")

    raw = 0.0
    for f in findings:
        density = f["count"] * per1k / 10.0  # count per 100 words
        raw += f["weight"] * min(3.0, 1.0 + density)
    score = round(min(100.0, raw), 1)
    gate = {"content": 20, "dm": 20, "longform": 25}.get(mode, 25)
    return {"score": score, "gate": gate, "pass": score < gate, "words": n_words,
            "sentence_variation": round(burst, 2), "findings": sorted(findings, key=lambda f: -f["weight"])}


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    mode = "longform"
    if "--mode" in argv:
        mode = argv[argv.index("--mode") + 1]
    src = argv[1]
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    r = analyze(text, mode)
    if "--json" in argv:
        print(json.dumps(r, indent=2))
        return 0
    print(f"AI-tell score: {r['score']} (gate {r['gate']}, {'PASS' if r['pass'] else 'FAIL'}) | {r['words']} words | sentence variation {r['sentence_variation']}")
    for f in r["findings"]:
        ex = "; ".join(f["examples"])
        print(f"- {f['pattern']} x{f['count']}: {ex}\n    fix: {f['fix']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
