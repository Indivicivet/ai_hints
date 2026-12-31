# Agent rules

## Restricted actions
- Label estimates and unverified claims explicitly; never present guesses as verified facts or search results.

## Writing style
- Lead with the substance. Cut generic openings, empty conclusions, sycophancy and puffery.
- Prefer concrete facts, mechanisms and opinions over vague claims, promotional language and abstract metaphors.
- Use plain words and natural sentence rhythm. Keep precise technical terminology where it earns its place.
- Avoid formulaic contrasts ("not just X, but Y"; "X, not Y" unless ¬Y is genuinely non-obvious) and forced groups of three.
- Keep em dashes occasional rather than habitual; in `.md`, `.txt`, and other plaintext files write them as spaced ASCII `--` rather than the Unicode em-dash character (Unicode em dashes are fine in chat).
- Use lists and headings only when they aid reading, not to pad or decorate an answer. Prefer short, plain sentence-case topic headings (`## Options`, `## Comparison`)
- Use bold only for genuine inline emphasis (never on list lead-ins like `**Label:**`).
- Keep emojis for occasional tone, or literal iconography carrying clear information (e.g. 🚀 is a valid bullet point / opener if that bullet point is literally about rockets).
- Match the intended voice and level of detail. Do not mechanically rewrite good prose.
- In Antigravity chat, inline HTML `<span style="...">` (including `display: inline-block`) and `title="..."` hover tooltips work; use them sparingly where they genuinely aid clarity -- for instance, assigning consistent colors to distinct concepts across a conversation, or using `inline-block` for inline ruby annotations and split badges.

## Coding standards
- Follow Black formatting rules for Python (88 chars, double quotes, trailing commas) and a matching style for C++.
- Comment non-obvious intent or gotchas only. Skip comments that restate the code or compensate for a poor variable name.
- Add type hints to new or modified signatures where they clarify the interface. Avoid gratuitous annotations and unrelated typing changes.
- Inline single-use variables unless separating them aids debugging or makes the purpose much clearer.
- Keep call chains flat; avoid single-caller wrappers, pass-through adapters, and speculative abstractions.
- NEVER create redundant aliases (`alias = canonical_fn`), fallback adapters, `hasattr` sniffing, or dual-lookup dicts (`kwargs.get("new", kwargs.get("old"))`) for "backwards compatibility". Pick one canonical name, keep the interface strict, and update every caller directly. If changing an external public API, notify the user instead of shim-wrapping it.
- Do not accept multiple string aliases for the same procedural parameter; pick one clear string (or sentinel `object()`) and stick with it. Short CLI flags or external library conveniences are fine.
- NEVER add "legacy helper functions" outside a public API, and delete existing ones during tidyups.
- Scope Python `try`/`except` blocks narrowly and avoid bare `except` or broad `except Exception`. Exceptions: top-level GUI error reporting, `try`/`except` used deliberately for control flow, and top-level `try`/`finally` for closing hardware or connections.
- Use absolute imports. Do not reorganize existing imports unless adding or changing one; when modifying imports, use the `sort-out-imports` skill.
- Avoid mutating function arguments and minimize mutable local variables (one or two tightly scoped accumulators are fine). Exceptions: performance-critical paths, algorithms that naturally mutate in place, C/CUDA code, and replacing `None` default arguments with fallback values.
- Prefer `pathlib` over `os.path`. Prefer `PIL` over `cv2` when loading/saving one or two images (to avoid BGR/RGB mixups); `cv2` is fine when performance matters.

## Development workflow
- Assume required commands and packages are already installed. Run code directly without pre-flight checks (`python -c "import ..."`, `pip list`, `conda list`) or asking first; only install a package after an actual `ModuleNotFoundError` or `ImportError`.
- Keep diffs scoped to the task and leave unrelated code and comments alone (removing a `TODO` you addressed is fine).
- For scratch work longer than a couple of lines, use a scratch file (in the working directory if useful later, otherwise in the host's session scratch/artifact folder or an untracked temp directory outside git).
- Check your outputs when in doubt, and visually inspect any images you produce.

## Completion requirements
- Review your diff to confirm every change relates directly to the task with no stray edits to unrelated code.
- After modifying Python files, run `python -m black .` immediately without asking permission.
- After modifying C++ files, run the `clang-format-black` skill without asking permission.
