---
name: handoff-doc
description: Compact the current conversation and user prompting into a handoff document for another agent or human to pick up, now or in the future.
---

Write a handoff document summarising the current conversation so a fresh agent or human can continue the work. Save to an appropriate place in the current workspace.

Include the date in the filename -- name as `HANDOFF-YYYY-MM-DD.md` if general for the folder you've been working in (note this could be a user-specified subfolder, not necessarily the root workspace directory), or `HANDOFF-<topic>-YYYY-MM-DD.md` if the conversation was for a specific discussion, feature, topic etc.

Start the document with the date and time you wrote it, the current commit ID (if relevant) and caveat if some claims are true now but may have moved on: check any state (branches, PRs, issues) before acting on it. Check for uncommitted changes and flag these to the user.

Record clearly what the user asked for. You may include verbatim (or possibly a slightly redacted or trimmed version of, using `[...]`) the initial prompt, and any major follow-up prompts that caused a lot of steering in the approach. You may include interjections about things that were clarified or updated later in the chat, with `[clarification: ...]` or similar. Skip any prompts that were for tiny detail tweaks. An example:

```
Initial prompt:
> create a banana simulator showing a 2D slide through a full ring of bananas (two layers? [...]) showing how they have 4~5 sides. I want to see the inside of the banana including seeds as applicable and the edge of the banana [...]. think about botany. I want a semi-photorealistic [later clarification: focus on general appearance first, photorealism later] 2D slice image.

Notable change:
> the packing so far is absolute garbage [...] you need to simulate how the bananas push against each other

Notable change:
> [...] I don't trust the "side numbers" at all because they all say 4 even though some are clearly 5 or 2(?). [...] [please] research
```

Do not duplicate content already captured in other artifacts in the repo. Reference them by path, URL or commit ID instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments or stated a specific purpose, treat them as a description of what the next session will focus on and tailor the doc accordingly.
