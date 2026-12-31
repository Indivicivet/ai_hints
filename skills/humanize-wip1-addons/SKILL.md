---
name: humanize-wip1-addons
description: Secondary humanization pass for softer, context-dependent AI habits -- inflated gravitas, indirect verbs, mechanical repetition, and flat cadence. Use alongside humanize-wip1 when prose still feels stiff or ceremonial, or when humanize-wip1-addons is requested.
---

# Humanize (WIP 1 -- context-dependent addons)

Apply these softer edits alongside `humanize-wip1` with judgment. Most of these patterns are weak signals in isolation -- intervene when several cluster together or drag a passage down, and leave deliberate stylistic choices alone.

## Deflate unearned gravitas and stock arcs

- Cut pseudo-profound wrappers (`"at its core"`, `"what really matters"`, `"the currency of"`, `"the architecture of"`) unless a metaphor clarifies an unfamiliar mechanism.
- Scale significance to the actual delta. Do not frame a routine speedup or patch as a milestone or sweeping trend, and replace stock `"despite challenges... continues to thrive"` or `"the future looks bright"` endings with the concrete open problem, ticket, or next step.
- In academic and technical drafts, replace self-praising boilerplate (`"to the best of our knowledge, this constitutes the first comprehensive..."`, `"rigorous analysis"`, `"careful evaluation"`, `"meticulous review"`) with the specific scope gap and actual method parameters.
- Cut straw-man objections nobody raised (`"I'm not saying X doesn't matter"`, `"don't get me wrong"`, `"a tempting approach would be"`). Keep genuine trade-offs and real objections the reader faces.
- When cutting vague appeals to prestige (`"experts say"`, `"industry reports show"`), either supply the concrete source and measurement or drop the claim -- never leave an unsourced assertion standing as bare fact.
- Strip unprompted brochure adjectives (`"vibrant"`, `"nestled"`, `"boasts"`, `"groundbreaking"`) from neutral docs and analysis, while keeping genuine enthusiasm and offers in actual pitches.

## Tighten indirect verbs, vague glue, and unquantified claims

- Prefer `"is"` and `"has"` over `"serves as"`, `"stands as"`, `"functions as"`, and `"features"` unless indicating a temporary role or distinct action.
- Replace vague association phrases (`"associated with"`, `"linked to"`, `"connected to"`) with the exact relationship (`"co-founded"`, `"triggered by"`, `"calls"`) when known; keep `"associated with"` when reporting an empirical correlation or genuinely unknown link.
- Name the actor when passive voice hides responsibility (`"We charged you twice"`, not `"An error was made"`). Keep passive voice in scientific methods sections (IMRaD), when the actor is unknown or irrelevant, and in compact UI or doc labels (`"No config file needed"`).
- Collapse stacked multi-word hedges (`"could potentially possibly"`) into a single calibrated qualifier (`"may"`, `"tends to"`, `"perhaps"`), keeping real epistemic uncertainty and safety or legal conditions intact.
- Unpack clusters of corporate compound modifiers (`"cross-functional, client-facing, data-driven"`), without policing ordinary grammatical hyphens.
- Pair claims of change with magnitude: in commit messages, replace vague verbs (`"improves"`, `"enhances"`, `"streamlines"`, `"leverages"`) with what changed and why; in quantitative prose, report effect sizes, units, or intervals alongside `p`-values.

## Break mechanical repetition without swapping tics

- Do not echo a heading in its opening sentence (`## Uptime` followed by `"Uptime is critical."`); begin directly with the substance.
- Combine consecutive sentences that repeat the same subject-verb opening mechanically (`"We checked the logs. We checked the config."`), while keeping deliberate rhythmic anaphora.
- Repeat the clearest noun or use a pronoun instead of cycling through strained synonyms for the same referent in one paragraph (`protagonist` / `main character` / `central figure` / `hero`).
- When removing a repetitive tic, vary the surrounding sentence shapes rather than mechanically replacing every instance with a new uniform tic (such as swapping five dashes for five parenthetical asides).

## Let human cadence in where personal voice fits

Apply only in essays, blog posts, opinions, and informal notes -- skip in specs, commit messages, and reference docs:

- Break uniform ~15-word sentence rhythm by mixing short direct sentences with occasional longer sentences that follow an idea through.
- Use honest first-person (`"I think"`) rather than corporate `"we"` when writing from an individual viewpoint.
- State mixed feelings and messy trade-offs plainly instead of forcing clean certainty, and allow occasional natural asides rather than sanding off every rough edge.
