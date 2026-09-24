---
type: note
title: Adding a Scene
created: 2026-09-12
modified: 2026-09-12
tags:
  - sailors-of-the-stars/Flow/Guide
---

# Adding a Scene

A scene is **something that happens on the page**. Standing truth about a person
is a codex entry, not a scene. Backstory that will never be dramatised stays on
the codex entry too — see the "not extracted" list in the migration report.

## The fastest way

`ctrl-p` → *Storyline: New scene*. It writes the frontmatter, files the page
under the right `Act N/` folder and names it. Prefer this to hand-creating files.

## Doing it by hand

1. Copy `templates/Scene.md`.
2. Filename: `AA-SS Title.md` — zero-padded act, then sequence.
   `01-09 The Courtyard Bolt.md`. Storyline parses this with
   `/^([^\s/-]+)-(\d+(?:\.\d+)?)\s/`.
3. Save under `Scenes/Act N/`.
4. Create the matching empty `SceneNotes/Title - Notes.md` and point
   `notesFile:` at it.

## Numbering

`sequence` is continuous across the whole project (1–50 at time of writing), not
restarted per act. To insert between 9 and 10, use `9.5` — Storyline accepts a
decimal and the filename pattern allows it. Renumber in bulk only via the
Storyline view, never by hand across files.

Change `act:` and Storyline **moves the file itself** into the new `Act N/`
folder and rewrites the filename prefix. Do not also move it manually.

## Body shape

Scenes migrated from character sheets look like this, and new ones should match:

```
> [!NOTE] Beat notes — moved here from [[Character]] § Section
> Locked canon, not prose.

<the locked beat text>

---

## Draft

<the actual prose>
```

Keep the beat notes above the rule. `excludeCommentsFromWordcount` is on, but the
callout still counts, so treat the wordcount as approximate until the draft
dominates.

## Statuses

`idea` → `draft` → `revised` → `final`. Everything migrated is `idea`. The
corkboard and kanban colour by status, so keeping these honest is what makes the
board useful.

Related: [[Storyline Field Reference]] · [[Scene Index]] · [[Codex Entries]]
