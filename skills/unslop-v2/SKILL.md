---
name: unslop-v2
description: Deep editing pass to strip AI phrasing, structural tells, and filler while keeping direct human voice. Use when explicitly asked to unslop further or run unslop-v2.
---

# Unslop v2

Edit text to strip AI patterns and keep a direct human voice.

## Process

1. Scan for the patterns below and cut or rewrite them.
2. Check voice and rhythm so the result does not read like sterile boilerplate.
3. Audit your own output against these exact rules (especially bolding, colons, dashes, and list structure) before returning it.

## Voice and rhythm

Cutting clichés is only half the job; flat, voiceless prose still reads like a machine.

- Take a stand when the facts warrant one instead of neutrally listing pros and cons.
- Vary sentence length. Let a short sentence land. Follow it with a longer one when the mechanism needs room.
- Acknowledge mixed trade-offs plainly ("fast, though annoying to debug at 3am" beats "impressive").
- Use "I" or "we" when writing from a person's perspective.
- Do not force symmetric structure onto messy reality.

## Content tells

1. Puffery: Cut "pivotal moment", "testament to", "evolving landscape", "setting the stage for", "indelible mark", "deeply rooted". State what happened.
2. Promotional adjectives: Cut "nestled", "vibrant", "breathtaking", "groundbreaking", "renowned", "stunning", "compelling", "seamless", "robust". Use neutral, specific descriptions.
3. Trailing `-ing` commentary: Cut tacked-on participles like ", highlighting...", ", ensuring...", ", reflecting...", ", showcasing...", ", fostering...". Delete the clause or state the concrete effect in its own sentence.
4. Vague attributions and name-dropping: Cut "Experts believe", "Industry reports suggest", "Some critics argue", or bare lists of outlets without what they said. Name the source and claim, or delete.
5. Formulaic resilience arcs: Cut "Despite challenges, X continues to thrive" and generic upbeat conclusions ("The future looks bright"). Replace with specific facts or stop when finished.
6. Feeling over mechanism: Cut phrases like "the database stays close at hand", "SQL you can read", or "types that follow your schema". Name the mechanism or measurement instead ("`.toSQL()` returns the exact query string", "renaming a column fails the build"). If a sentence could appear unchanged in another project's docs, cut it.

## Word-level tells

7. AI vocabulary: Replace "additionally", "crucial", "delve", "enduring", "enhance", "garner", "interplay", "intricate", "landscape" (abstract), "showcase", "tapestry" (abstract), "underscore" with plain words.
8. Fancy ways to say "is" or "has": Replace "serves as", "stands as", "boasts", "features", "acts as" with "is" or "has".
9. Inflated synonyms and filler phrases:
   - "utilize" or "leverage" -> "use"
   - "facilitate" -> "help"
   - "numerous" -> "many"
   - "in order to" -> "to"
   - "due to the fact that" -> "because"
   - "in the event that" -> "if"
   - "it is important to note that" -> delete
   - Standard shorthand ("e.g.", "i.e.", "etc.") is fine; leave it alone.
10. Abstract metaphor nouns: Replace "substrate" ("base"), "wedge" ("add"), "vector" ("way" or "method"), "locus", "vantage", "nexus", "primitive" as noun, "surface" as in API surface, "bedrock", "scaffolding", "modality", "paradigm", "gold-plating" ("more than the job needs"), "ratchet" ("a limit that only tightens"), "evacuate" for moving code ("move out"), "endgame" ("final phase"), "north star", "flywheel".
11. Weak verb + adverb: Replace "runs quickly" or "significantly improves" with a stronger verb or the measured number.
12. Stacked hedging: Collapse "could potentially be argued that it might" to "may".

## Structural and punctuation tells

13. Formulaic contrasts: Cut "Not just X, but Y", "It's not X; it's Y", and false ranges ("from X to Y" when X and Y sit on no real scale). State the point directly.
14. Forced groups of three and synonym cycling: Use the natural count of items, and repeat the clearest noun instead of cycling through four synonyms in one paragraph.
15. Em dashes: Do not use em dashes (or spaced hyphens acting as em dashes). Split the sentence, use commas, or use parentheses.
16. Mid-sentence colons: Keep colons for introducing lists or code/examples. Rewrite mid-sentence theatrical colons ("Here is the catch: most parsers fail" -> "Most parsers fail here").
17. Boldface restraint: Use `**` only for genuine emphasis where missing a word changes the meaning (e.g. "do **not** mutate inputs"). Never bold list lead-ins (neither `**Label:** detail` nor `**Label.** Detail`), proper nouns, acronyms, or UI buttons. Use backticks or single quotes for identifiers and labels (`Edit Ranges`, `'Install'`). When a list item has a short label that merely repeats the sentence, drop the label and write prose.
18. Headings, quotes, and emojis: Use sentence-case headings, straight quotes (`"` and `'`), and no decorative emojis.
19. Active voice and one idea per sentence: Prefer active voice ("the loader parses the file", not "the file is parsed by the loader") unless the actor is irrelevant. Split sentences that force the reader to backtrack.
20. Chatbot wrapper text: Cut "I hope this helps!", "Let me know if...", "Great question!", "You're absolutely right!", "Certainly!", and cutoff disclaimers ("While specific details are limited...").
