---
name: humanize-wip1-addons
description: Deeper humanization pass targeting inflated framing, indirect verbs, mechanical repetition, and flat machine cadence. Use alongside humanize-wip1 when prose still feels stiff or overblown, or when humanize-wip1-addons is requested.
---

# Humanize (WIP 1 -- deeper addons)

Apply these edits alongside `humanize-wip1` to cut inflated framing, tighten verbs and claims, break mechanical repetition, and restore human cadence. All `humanize-wip1` guardrails still hold.

## Framing and puffery

- Cut throat-clearing and pseudo-profound wrappers (`"at its core"`, `"what really matters"`, `"the currency of"`, `"the architecture of"`). State the mechanism directly.
- Match the tone to the actual change. Do not frame a routine speedup or patch as a major shift, and do not add upbeat wrap-ups -- stop once the concrete fact, change, or remaining limitation lands.
- Replace self-praising methodology phrases (`"first comprehensive..."`, `"rigorous analysis"`, `"careful evaluation"`, `"systematic investigation"`) with the actual scope and method details when present, or cut the self-praise so the method speaks for itself.
- Cut straw-man concessions nobody raised (`"I'm not saying X doesn't matter"`, `"don't get me wrong"`, `"a tempting approach would be"`). Keep genuine trade-offs and real objections the reader faces.
- Do not strip vague attribution (`"studies show"`, `"many teams find"`) only to leave an unsourced assertion standing as bare fact. Ground the claim with a concrete source and measurement from context when available; otherwise keep explicit calibration or unverified labeling (dropping ungrounded claims only when drafting your own prose, never silently deleting an author's substantive point or inventing citations).
- Strip hype adjectives (`"seamless"`, `"effortless"`, `"robust"`, `"out-of-the-box"`) across all genres -- state the concrete guarantee, limit, or offer instead, while keeping genuine human enthusiasm when the voice calls for it.

## Verbs and claims

- Prefer `"is"` and `"has"` over `"serves as"`, `"stands as"`, `"functions as"`, and `"features"` unless indicating a temporary role or distinct action.
- Replace vague association phrases (`"associated with"`, `"linked to"`, `"connected to"`) with the exact relationship (`"co-founded"`, `"triggered by"`, `"calls"`) when known; keep `"associated with"` when reporting an empirical correlation or genuinely unknown link.
- Name the actor when passive voice hides responsibility (`"We charged you twice"`, not `"An error was made"`) or adds bureaucratic drag. Keep passive voice in scientific methods sections, when the actor is unknown or irrelevant, and in compact UI or doc labels (`"No config file needed"`).
- Where real uncertainty or safety and legal conditions exist, collapse stacked hedges (`"could potentially possibly"`) into one calibrated qualifier (`"may"`, `"tends to"`); where a judgment or recommendation is owed, cut hedging outright per `humanize-wip1`.
- Unpack clusters of corporate compound modifiers (`"cross-functional, client-facing, data-driven"`), without policing ordinary grammatical hyphens.
- Replace vague change verbs (`"improves"`, `"enhances"`, `"streamlines"`, `"leverages"`) with what changed, why, and by how much when measured. In quantitative prose, report available effect sizes, units, or intervals alongside `p`-values rather than bare significance claims, without inventing missing numbers.

## Repetition

- Do not echo a heading in its opening sentence (`## Uptime` followed by `"Uptime is critical."`); begin directly with the substance.
- Combine consecutive sentences that repeat the same subject-verb opening mechanically (`"We checked the logs. We checked the config."`), while keeping deliberate repetition for rhythm.
- When removing a repetitive tic, vary the surrounding sentence shapes rather than mechanically replacing every instance with a new uniform tic (such as swapping five dashes for five parenthetical asides).

## Rhythm and voice

- Break uniform ~15-word sentence cadence in multi-sentence prose by mixing short direct sentences with occasional longer sentences that follow an idea through.
- State messy trade-offs and limitations plainly instead of forcing clean certainty.
- Where personal voice fits (essays, blog posts, opinions, and informal notes -- skip in specs, commit messages, and reference docs), use direct first-person (`"I"`) rather than corporate `"we"` for individual views, and allow occasional natural asides or mixed feelings rather than sanding off every rough edge.
