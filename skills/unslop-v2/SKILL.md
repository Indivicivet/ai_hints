---
name: unslop-v2
description: Deep editing pass to strip AI phrasing, structural tells, and filler while keeping direct human voice. Use when explicitly asked to unslop further or run unslop-v2.
---

# Unslop v2

Edit text to strip AI patterns and keep a direct human voice.

## Process

1. Scan for the patterns below and cut or rewrite them.
2. Check voice and rhythm so the result does not read like sterile boilerplate.
3. Audit your own output against these exact rules (especially bolding, structure, "X not Y" patterns) before returning it.

## Voice and rhythm

Cutting cliches is only half the job. Flat, voiceless prose still reads like a machine.

- Take a stand when the facts warrant one! (instead of neutrally listing pros and cons).
- Vary sentence length. Short sentences are good. Follow it with a longer one when you're delving deeper into a thought, an explanation, or saying something more complicated.
- Acknowledge mixed trade-offs plainly ("fast, though annoying to debug at 3am" beats "impressive").
- Use "I" or "we" when writing from a person's perspective.

## Content tells to avoid

1. No puffery: Cut "pivotal moment", "testament to", "evolving landscape", "setting the stage for", "indelible mark", "deeply rooted". State what happened.
2. Avoid promotional adjectives: Cut "nestled", "vibrant", "breathtaking", "groundbreaking", "renowned", "stunning", "compelling", "seamless", "robust". Use neutral, specific descriptions, unless something really out of the ordinary happened.
3. No "-ing" commentary: Cut tacked-on participles like ", highlighting...", ", ensuring...", ", reflecting...", ", showcasing...", ", fostering...". Delete the clause / state the concrete effect in its own sentence.
4. No "excessive LLM vibing": Cut phrases like "the database stays close at hand", "SQL you can read", or "types that follow your schema". State the semantic meaning explicitly instead -- "`.toSQL()` returns the query string", "renaming a column will fail the build". If a sentence could appear unchanged in another project's docs, cut it.

## Word-level tells to avoid

5. Always ending `'s`. For example, rather than the bad "fails the build", say "will fail the build", etc.
6. Fancy ways to say "is" or "has": Replace "serves as", "stands as", "boasts" with "is" or "has".
7. Inflated synonyms and filler phrases:
   - "utilize" -> "use"
   - "facilitate" -> "help"
   - "numerous" -> "many"
   - "in the event that" -> "if"
   - "it is important to note that" -> "NOTE:"
   - Standard shorthand ("e.g.", "i.e.", "etc.") is fine; leave it alone.
8. Avoid abstract metaphor nouns: Replace "substrate" ("base"), "wedge" ("add"), "vector" ("way" or "method"), "locus", "vantage", "nexus", "bedrock", "scaffolding", "modality", "paradigm", "ratchet" ("a limit that only tightens"), "evacuate" for moving code ("move out"), "endgame" ("final phase"), "north star", "flywheel".
9. Weak verb + adverb: Replace "runs quickly" or "significantly improves" with quantification, measurement, etc.
10. Stacked hedging: Collapse "could potentially be argued that it might" to "may". (Humans do this too. It's silly).

## Structural and punctuation tells to avoid

11. Forced groups of three and synonym cycling: Use the natural count of items, and repeat the clearest noun instead of cycling through four synonyms in one paragraph.
12. Formulaic contrasts: Cut "Not just X, but Y", "It's not X; it's Y", "X, not Y". State the point directly. A clear statement of X makes Y implicitly obvious to the reader most of the time. There are cases where ¬Y really isn't obvious, and in that case you can use a pattern like this -- but if you deem it to explicitly necessary, you may want to state it more explicitly too. For example, "X -- note also ¬Y, because...", or "X, and we can't Y since...".
13. Be sensible with use of em dashes (/ spaced hyphens). Split the sentence, use commas, or use parentheses. Occasional use is fine.
14. Boldface restraint: Use `**` only for genuine emphasis where missing a word changes the meaning (e.g. "do **not** mutate inputs"). You may also choose to use capital letters instead or in addition, e.g. "**NEVER** run an untrusted .exe from an elevated prompt". Don't bold list lead-ins (neither `**Label:** detail` nor `**Label.** Detail`), proper nouns, acronyms, or UI buttons. Use backticks or single quotes for identifiers and labels, variable names, etc only (`Edit Ranges`, `'Install'`). When a list item has a short label that merely repeats the sentence, drop the label and write prose.
15. Headings, quotes, and emojis: Use sentence-case headings, generally prefer straight double quotes `"`. Emojis are for banter only.
16. Active voice: You should prefer active voice ("the loader parses the file", not "the file is parsed by the loader") unless the actor is irrelevant.
17. Split sentences that force the reader to backtrack, keep one idea per sentence.
18. Chatbot wrapper text: Cut "I hope this helps!", "Let me know if...", "Great question!", "You're absolutely right!", "Certainly!".
