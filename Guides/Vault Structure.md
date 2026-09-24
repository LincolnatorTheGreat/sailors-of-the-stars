---
type: note
title: Vault Structure
created: 2026-09-12
modified: 2026-09-12
tags:
  - sailors-of-the-stars/Book/I
  - sailors-of-the-stars/Flow/Guide
---

# Vault Structure

## Why the folders are fixed

The Storyline plugin takes no folder settings. In `main.js` it computes every
path from the project file's own location:

```
baseFolder       = StoryLine/Sailors of the Stars
sceneFolder      = <base>/Scenes
characterFolder  = <base>/Codex/Characters
locationFolder   = <base>/Codex/Locations
codexFolder      = <base>/Codex
notesFolder      = <base>/Notes
sceneNotesFolder = <base>/SceneNotes
researchFolder   = <base>/Research
archiveFolder    = <base>/Archive
```

The project file must be `<folder>/<same name>.md`. Rename the folder without
renaming the file and the project disappears.

On startup Storyline scans `Scenes/` **and** `Notes/`, then sorts by the `type:`
in frontmatter. That is why a stray `type: scene` in `Notes/` shows up as a
phantom scene, and why an untyped page shows up nowhere.

## Outside StoryLine/

`Guides/`, `templates/`, `README.md` and `Welcome.md` sit at the vault root.
Storyline ignores them. Keep it that way — nothing that is not story material
should live under the project folder.

## If Book I outgrows this

Storyline supports a **series**: several book projects sharing one codex, each
with its own scene numbering. Worth converting once Book I is actually drafted
and act-as-book stops being comfortable. Converting means creating per-book
project files and setting `sharedCodex`; the codex does not move.

Related: [[README]] · [[Storyline Field Reference]]
