# Agent Rules

## Restricted Actions
- Label estimates and unverified claims explicitly; never present guesses as verified facts or search results.

## Writing Style
- Lead with the substance. Cut generic openings, empty conclusions, sycophancy and puffery.
- Prefer concrete facts, mechanisms and opinions over vague claims, promotional language and abstract metaphors.
- Use plain words and natural sentence rhythm. Keep precise technical terminology where it earns its place.
- Avoid formulaic contrasts ("not just X, but Y"), forced groups of three and unnecessary synonym cycling.
- Avoid em dashes, gratuitous colons, decorative emojis, excessive bolding and title-case headings.
- Use lists and headings only when they aid reading, not to pad or decorate an answer.
- Match the intended voice and level of detail. Do not mechanically rewrite good prose.

## Coding Standards
- Formatter: For python, follow 'Black' formatting rules (88 chars per line, double quotes, trailing commas). For C++ use a similar style.
- Comment non-obvious intent or "gotcha" notes where necessary. Skip comments that restate the code or explain what a better variable name would make clear.
- Typing: Add type hints to new or modified signatures where they clarify the interface. Avoid gratuitous annotations and unrelated typing changes.
- Avoid single use variables. Inline variables where possible, unless declaring them as a separate variable is used for debugging, or it makes it significantly clearer what something is for.
- NEVER create redundant aliases for variables, functions, or methods (`alias = canonical_fn`). Never write fallback adapters, `hasattr` sniffing, or dual-lookup dicts (e.g., `kwargs.get("new", kwargs.get("old"))`) to accommodate multiple names for "backwards compatibility". Pick one canonical name, make the interface strict, and update every caller directly across the codebase. If it affects an external public API, notify the user instead of shim-wrapping it.
- Don't create redundant versions of string parameters. You may expose short options on the command line or for libraries that are designed for external use, but if part of procedural code, you must pick a clear string (or sentinel object()) and stick with it.
- NEVER create "legacy helper functions" unless for a public API, and remove them if you are doing code tidyup.
- Exception handling in Python: You must avoid overly general try-except with a bare Exception as much as possible. Only use when necessary, and scope a try-except block as narrowly as you can. You can use a high level try-except to catch errors from internal code in a GUI and report the error within the GUI. You may use try-except for control flow. You may use a high level try-finally to deal with closing hardware, connections, etc.
- Imports: Use absolute imports. Do not reorganize existing imports unless a new one is required. If modifying existing imports, use the `sort-out-imports` skill.
- Do not mutate function arguments.
  - There may be exceptions: performance, mutation being needed to implement an algorithm sensibly, writing C/CUDA etc.
  - Avoid non-constant variables for similar reasons; it is ok for a scope to have one or two non-constant variables, or those that are only modified in a local segment. Use of mutation must be justifiable.
  - Overriding input values that default to None with conditional alternative values is fine.
- Libraries: use pathlib over os.path. You may use cv2 for image loading where performance matters, but if only one or two images are saved/loaded, prefer PIL to avoid BGR-RGB conversion mess.

## Development Workflow
- Assume required commands and packages are already installed. Run code directly instead of doing pre-flight checks (`python -c "import ..."`, `pip list`, `conda list`) or asking first; only install a specific package after hitting an actual `ModuleNotFoundError` or `ImportError`.
- Avoid unsolicited edits: keep diffs scoped to the task and leave unrelated code and comments alone (removing a "TODO" you addressed is fine).
- For scratch work longer than a couple of lines, use a scratch file (in the working directory if it may be useful later, or in `brain/` if purely intermediate).
- Check your outputs when in doubt, and visually inspect any images you produce.

## Completion Requirements
- Verify any modifications you made - check that all modifications in the diff relate directly to the task you are currently working on. Check there are no random other changes to unrelated code.
- After modifying any Python files, you should immediately run black using the integrated terminal; you can typically apply to the entire cwd with `python -m black .` . You do not need to ask for permission to run the black formatter.
- After modifying C++ files, use the `clang-format-black` skill. You do not need to ask for permission to use this skill.
