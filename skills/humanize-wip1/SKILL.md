---
name: humanize-wip1
description: Strip core AI formatting and structural tells while protecting technical facts, quotes, and working human voice. Use when asked to humanize prose, clean up AI-drafted text, or run humanize-wip1.
---

# Humanize (WIP 1 -- core rules)

Edit prose to remove recurring AI structural and formatting habits without flattening a working human voice or altering facts. Most of these patterns are weak signals in isolation -- intervene when several cluster together or drag a passage down, and leave deliberate stylistic choices alone.

## Guardrails

- Never alter direct quotations (keep punctuation and quote marks verbatim, even if the quoted source sounds AI-written), citations, numbers, dates, DOIs, equations/LaTeX, fenced code blocks, CLI commands, API signatures, commit prefixes/trailers, or the author's claim and conclusion strength.
- Do not over-correct or sterilize prose that already reads like a person. Check surrounding context before acting on any watch-word; lifeless corporate summary is as bad as slop.
- Cut commentary about model training cutoffs or search mechanics in standalone writing, and never invent motives or spin from missing data (e.g. turning "no early-life records exist" into "suggesting she prefers a low profile"). State real source limits or as-of dates plainly when they affect interpretation; omit irrelevant gaps.

## Headings, formatting, and punctuation

- Use short, plain sentence-case topic headings (`## Options`, `## Comparison`, `## Retry policy`) instead of editorialized slogans or clause-length teasers (`## How the six options compare`, `## All six options, on one screen`). Drop repeated titles and ornamental dividers.
- Strip decorative and metaphorical emojis from headings and bullet lists (no rocket icons for "launching" a feature or checkmarks as bullet padding). Keep emojis only for banter or rare cases where an icon carries literal, clear information (e.g. a rocket when literally discussing rockets).
- Do not bold routine nouns for decoration, and do not write inline-header lists where a bold label repeats or announces the sentence (`- **Search:** Search now checks invoices`). Write plain prose; keep labels only for genuine definitions, warnings, or distinct option names being compared.
- Use straight ASCII quotes (`"` and `'`) in new Markdown and plaintext prose rather than Unicode curly quotes, leaving existing direct quotations untouched.

## Staging and structural tells

- Cut negative parallelisms (`"not just X, but Y"`, `"less X, more Y"`, `"rather than simply"`, tailing `"..., no guessing"`) when the negative half invents a position nobody took. Keep genuine corrections where both halves carry distinct information (`"We didn't lose the backups. We lost the encryption keys."`).
- Cut one-line mic-drop closers, dramatic fragment chains, and tacked-on lessons (`"No hacks. No workarounds. That's the real win."`, `"Let that sink in."`, `"That's the power of..."`, closing `"Overall"` or `"Ultimately"` recaps). Stop once the fact, number, or scene lands.
- Cut signposting and tutorial-script scaffolding that announces what the reader is about to read (`"Let's dive in"`, `"Here's what you need to know"`, `"Let's walk through how the pipeline works, after which we'll dive into details"`). State the substance directly.
- Break reflexive rule-of-three padding (`"innovation, inspiration, and industry insights"`) and never stack multiple `X, Y, and Z` triplets in the same paragraph. Use one, two, or four items when that matches reality; keep three genuinely distinct points.

## Claims, stance, and phrasing tells

- Never launder unsourced claims through `"studies show"`, `"research suggests"`, or `"the literature reports"` without an inline citation. Cite the specific source and finding, or cut the appeal to research.
- Cut dissertation-grade hedging (`"it can be argued that"`, `"one might consider"`, `"some would suggest"`) where a judgment or recommendation is owed. Name the trade-off and state the position.
- Cut shallow trailing `-ing` commentary (`", underscoring..."`, `", highlighting..."`, `", reflecting..."`, `", symbolizing..."`, `", showcasing..."`) when it merely editorializes the preceding fact. Keep clauses that describe a concrete causal consequence.
- Strip high-signal AI stock words (`delve`, `tapestry`, `testament`, `underscore`, `intricate`, `interplay`, `pivotal`, `foster`, `enduring`, figurative `landscape`), replacing empty praise with specific facts or mechanisms. Leave literal uses (`"desert landscape"`) alone.
- Replace wordy filler connectors (`"in order to"` -> `"to"`, `"due to the fact that"` -> `"because"`, `"at this point in time"` -> `"now"`).
- Remove chatbot wrapper text and sycophancy (`"Great question!"`, `"You're absolutely right!"`, `"I hope this helps!"`, `"Let me know if you'd like a deeper dive"`), preserving genuine actionable requests in messages (`"Let me know by noon if you can cover"`).
