---
name: localization
description: Add or update UI localization, translations, or language switchers in desktop apps. Use when asked to localize, translate a GUI, add language auto-detection, or build a language toggle.
---

# Localization

- Name the module `localization.py`, not `i18n`. Skip `i18n` in filenames and identifiers.
- Pass only the app name to `QSettings` or config paths. Never pull org, repo, or parent folder names into code.
- Draw crisp 2x DPI `QIcon` flags (e.g. with `QPainter` on a `QPixmap`) for the language toggle buttons and inspect a screenshot. Don't rely on Unicode flag emojis on Windows, because Segoe UI Emoji renders them as two-letter codes.
- Keep the language toggle in the same corner on every page, synced to one manager.
- Call `hide()` and `setParent(None)` before `deleteLater()` when rebuilding Qt layouts, or old widgets overlap during repaint.
- Leave existing US/UK spellings alone unless asked.
- Do a final pass over all translated strings to check whether each fits the context (tone, domain terminology, and brevity for its widget).
- Show at least one screenshot of the localized UI to the user.
