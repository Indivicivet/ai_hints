---
name: localization
description: Add or update UI localization, translations, or language switchers in desktop apps. Use when asked to localize, translate a GUI, add language auto-detection, or build a language toggle.
---

# Localization

- Name the module `localization.py`, not `i18n`. Skip `i18n` in filenames and identifiers.
- Pass only the app name to `QSettings` or config paths. Never pull org, repo, or parent folder names into code.
- Don't use Unicode flag emojis on Windows; Segoe UI Emoji renders them as two-letter codes. Draw 2x DPI `QIcon` flags and inspect the screenshot.
- Keep the language toggle in the same corner on every page, synced to one manager.
- Call `hide()` and `setParent(None)` before `deleteLater()` when rebuilding Qt layouts, or old widgets overlap during repaint.
- Leave existing US/UK spellings alone unless asked.
