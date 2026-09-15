---
type: note
title: Welcome
tags:
  - sailors-of-the-stars/Flow/Index
---

# Sailors of the Stars

Vault reorganized 2026-09-12 onto the No Boilerplate *Writers* vault structure, with the
folder contract the **Storyline** plugin actually expects.

## Where things live

| Folder | What it holds | Storyline calls it |
|---|---|---|
| `StoryLine/Sailors of the Stars/Scenes/Act N/` | Scene pages, `NN-NN Title.md` | scene folder |
| `StoryLine/Sailors of the Stars/SceneNotes/` | One notes file per scene | scene notes |
| `StoryLine/Sailors of the Stars/Codex/Characters/` | Character sheets | codex characters |
| `StoryLine/Sailors of the Stars/Codex/Locations/` | Places | codex locations |
| `StoryLine/Sailors of the Stars/Codex/Factions/` | Factions (custom category) | codex |
| `StoryLine/Sailors of the Stars/Research/` | World Bible, Techno-Puritanism, magic | research |
| `StoryLine/Sailors of the Stars/Notes/` | Plot outline, TODO, `#sailors-of-the-stars/Flow/Fleeting` ideas | notes |
| `StoryLine/Sailors of the Stars/Archive/` | Superseded session logs | archive |
| `templates/` | Scene / Character / Location / Research / Fleeting | — |

These paths are **not** a style preference. Storyline derives every one of them
from the project file's location, so renaming a folder disconnects that view.

## First run

1. Open this folder as a vault.
2. Settings → Community plugins → enable **Storyline**.
3. Storyline settings → root `StoryLine`, active project
   `StoryLine/Sailors of the Stars/Sailors of the Stars.md`. (Already written to `data.json`.)
4. Codex → Add category → **Factions**, folder `Codex/Factions`.
5. `ctrl-p` → *Storyline: Open Storyline view*. Scenes appear in reading order.

## Conventions carried over from No Boilerplate

- **Links, not folders.** Folders exist only where Storyline requires them.
- **Tags for type**, filenames for identity: `#sailors-of-the-stars/Flow/Fleeting` for raw ideas,
  `#sailors-of-the-stars/Flow/Outline` for plot pages, `#sailors-of-the-stars/Flow/Archive` for superseded material.
- **Ideas are fleeting notes.** Process them into locked canon on a codex or
  research page, or delete them. Don't let `Notes/` become a second bible.
- **Plain text, one idea per page.** High cohesion, low coupling.

## Guides

[[README]] is the maintenance contract. Guides: [[Vault Structure]] · [[Adding a Scene]] · [[Codex Entries]] · [[Canon Locks and Open Names]] · [[Notes, Ideas and the FLAP Loop]] · [[Tag Scheme]] · [[Storyline Field Reference]] · [[Working With AI Assistants]] · [[Export and Publish]]

Related: [[Scene Index]] · [[Sailors of the Stars]] · [[Characters]] · [[World Bible]] · [[TODO]]
