# AI Hints

Agent rules, coding guidelines, formatting standards, opinionated workflows, skills to avoid common gotchas, etc.

## Setup

### Antigravity

~/.gemini/config/plugins.json:
```
{
  "entries": [
    {
      "path": "... repo folder ..."
    }
  ]
}
```

and add "... repo folder .../" to Antigravity settings -> General -> File Access Rules
(if using skills: just read. if you want to build on it, e.g. using `/create-global-skill`, then also give write access)

### Claude Code

(untested)
Run the helper script:
```
python claude_setup.py
```

This will symlink (or junction on Windows) the entire `~/.claude/skills` folder to this repo, and set up or append `@/path/to/rules/AGENTS.md` in `~/.claude/CLAUDE.md`.

Note: Claude Chat / Cowork run in Anthropic cloud. You can manually upload skills in the app but must do this one at a time.

Alternatively, if you have other Claude skills, you can run:
```
python claude_setup.py --individual
```
This will symlink/junction each skill individually into `~/.claude/skills/<skill-name>` instead.
IMPORTANT: This means you must re-run the script whenever new skills are added.

### Codex

Skills: Settings -> Plugins -> Add -> Add Marketplace -> enter either local folder or `indivicivet/ai_hints`
Then click this "Marketplace" to install the ai-hints plugin.
IMPORTANT: Codex caches installed plugins, so refresh on pull.

AGENTS.md: Symlink ~/.codex/AGENTS.md to rules/AGENTS.md (or copy-paste), e.g. in admin command prompt:
```
mklink "%USERPROFILE%\.codex\AGENTS.md" "%CD%\rules\AGENTS.md"
```

## Skills

Skills developed based on workflow, desired assumptions etc -- typically using Gemini 3.8 Flash:

### General

- [avoid-those-mistakes](./skills/avoid-those-mistakes/SKILL.md): Diagnose agent mistakes or flawed prompt/skill guidance and update governing skills or AGENTS.md.
- [bro-rethink](./skills/bro-rethink/SKILL.md): Stop and re-evaluate when thinking was lazy, ungrounded, or superficial.
- [competent-contractor](./skills/competent-contractor/SKILL.md): Work autonomously with timed review windows at points of uncertainty or missing context.
- [concise](./skills/concise/SKILL.md): Cut filler, omit preamble, and compress output to bare essentials.
- [create-global-skill](./skills/create-global-skill/SKILL.md): Draft a cross-cutting, personal skill in ai_hints regardless of active workspace.
- [create-project-skill](./skills/create-project-skill/SKILL.md): Draft a project-specific skill inside the current workspace repository.
- [direct-web-cite](./skills/direct-web-cite/SKILL.md): Verify and extract verbatim quotes from live web pages as unmanipulated HTML citations.
- [handoff-doc](./skills/handoff-doc/SKILL.md): Compact the current conversation and user prompting into a dated handoff document for another agent or human. Loosely based on Matt Pocock's `handoff`, with key opinion differences -- saves into the workspace (not TEMP), preserves the initial and major steering prompts -- plus other moderate tweaks.
- [humanize-wip1](./skills/humanize-wip1/SKILL.md): Core anti-slop editing rules distilled from `blader/humanizer` and `kimhons/humanize`, protecting technical facts, quotes, and working human voice.
- [humanize-wip1-addons](./skills/humanize-wip1-addons/SKILL.md): Deeper humanization pass covering inflated framing, indirect verbs, mechanical repetition, and personal cadence.
- [interaction](./skills/interaction/SKILL.md): Choose fast, direct UI controls (radio buttons over small dropdowns, synced slider + numeric input, disabled slider wheel).
- [jira](./skills/jira/SKILL.md): Sensible Jira habits / workflow.
- [mathematical-audience](./skills/mathematical-audience/SKILL.md): Frame technical concepts for a mathematically experienced reader without assuming niche domain vocabulary.
- [pitch-higher](./skills/pitch-higher/SKILL.md): Nudge the last explanation a step higher in assumed competence and density.
- [pitch-lower](./skills/pitch-lower/SKILL.md): Nudge the last explanation a step lower in assumed background, unpacking jargon and steps.
- [skill-writing](./skills/skill-writing/SKILL.md): Draft, review, or refine an agent skill with anti-slop and opinionated constraints.
- [stem-split](./skills/stem-split/SKILL.md): Extract or combine `.wav` tracks from `.stem.m4a` files using `ffmpeg` with unity-gain `amix`.
- [transcribe](./skills/transcribe/SKILL.md): Extract image text with optional kana reading/pronunciation (`ro`), translation (`tl`), and nuance explanation (`explain`).
- [tutoring](./skills/tutoring/SKILL.md): Interactive study companion alongside a textbook or course using `course_summary.md`, `user_progress.md`, and `agent_details.md`.
- [tutoring-setup](./skills/tutoring-setup/SKILL.md): Ingest and digest learning material and initialize the study files (`course_summary.md`, `user_progress.md`, `agent_details.md`) for use with `tutoring`.
- [unslop-v2](./skills/unslop-v2/SKILL.md): Editing pass to strip AI phrasing and structural tells while keeping direct human voice.
- [visual-layout](./skills/visual-layout/SKILL.md): Give the main result and action visual priority, and cut labels that repeat context across GUIs, dashboards, and documents.

### Coding-specific

- [clang-format-black](./skills/clang-format-black/SKILL.md): Format C/C++ (and supported languages) using clang-format with a black-esque style configuration.
- [desktop-gui](./skills/desktop-gui/SKILL.md): Guidelines for building desktop GUIs (PySide6 default, slider-spinbox sync, theme safety).
- [large-task-git-usage](./skills/large-task-git-usage/SKILL.md): Manage branches and step-by-step checkpoint commits during multi-step, large-scope tasks.
- [localization](./skills/localization/SKILL.md): Guidelines for localizing things such as GUIs, slightly focused on pyside-type desktop GUIs on windows.
- [optimizer-cma](./skills/optimizer-cma/SKILL.md): Run black-box optimization with CMA-ES using clean ask-tell loops, native bounds, and evaluated baselines.
- [safe-commit](./skills/safe-commit/SKILL.md): Stage specific files, review staged diffs, and write structured commit messages.
- [sort-out-imports](./skills/sort-out-imports/SKILL.md): Tidy Python imports via isort and enforce explicit namespace imports.
- [strong-black](./skills/strong-black/SKILL.md): Run black, inspect diffs for awkward wrapping or comment artifacts, manually fix layout, and re-run black.

### pstack Skills

Engineering principles and discipline adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) (Lauren Tan / `@poteto`):

- [principle-fix-root-causes](./skills/principle-fix-root-causes/SKILL.md): Trace bugs to root cause; no symptom-guard band-aids. (essentially unmodified)
- [principle-laziness-protocol](./skills/principle-laziness-protocol/SKILL.md): Minimal diffs, consolidated decisions, and deletion over addition. (Diverged: call-hierarchy and pass-through rules folded into `rules/AGENTS.md`, sentence-case heading)
- [principle-minimize-reader-load](./skills/principle-minimize-reader-load/SKILL.md): Interface compression and reduced mutable state. (Diverged: single-caller wrapper and pass-through layer rules folded into `rules/AGENTS.md`, sentence-case heading)

### Matt Pocock Skills

Workflows and feedback loops adapted from [mattpocock/skills](https://github.com/mattpocock/skills):

- [grilling](./skills/grilling/SKILL.md): Stress-test plans and assumptions through structured design-tree interview rounds. (Diverged: stripped emojis and bolding to match `rules/AGENTS.md`, limited sub-agent dispatch to multi-step exploration, consolidated standalone prompt)
