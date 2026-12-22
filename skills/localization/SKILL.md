---
name: localization
description: Add or update UI localization, translations, or language switchers in desktop apps. Use when asked to localize, translate a GUI, add language auto-detection, or build a language toggle.
---

# Localization

Stop these default habits when adding localization:

- **Name the module `localization.py` (or plain equivalent), not `i18n`.** Do not use `i18n` jargon in filenames, variables, or helper names.
- **Do not hardcode org or repo names into `QSettings` or config paths.** Never scrape a parent directory name or repository name into settings keys; pass the app name alone.
- **Do not use Unicode flag emojis on Windows.** Segoe UI Emoji omits regional flags and renders them as bare two-letter country codes. Draw `QIcon` flags (2x DPI) instead and visually inspect the rendered toggle.
- **Put the language switcher in the same corner on every page.** Keep it fixed in the top-right (or whichever corner the main workspace uses) across startup screens, pickers, and the main view, synced to one manager.
- **Hide and unparent before `deleteLater()` when rebuilding layouts.** In Qt, calling `takeAt()` and `deleteLater()` alone leaves old widgets overlapping new ones during repaint; call `hide()` and `setParent(None)` first.
- **Leave existing English spelling alone unless asked.** Do not burn diffs rewriting US vs UK spellings in existing copy (such as `center` vs `centre`).
